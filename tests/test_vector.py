import os
import subprocess
import sys
from dataclasses import replace
from pathlib import Path

import pytest

np = pytest.importorskip("numpy")

from bodycraft.config import load_config  # noqa: E402
from bodycraft.evaluate import ablation_of, evaluate, fusion_subsets, parse_fusions  # noqa: E402
from bodycraft.ingest import ingest_corpus  # noqa: E402
from bodycraft.labels import LabelledQuestion  # noqa: E402
from bodycraft.retrieve import retrieve  # noqa: E402
from bodycraft.search import search  # noqa: E402
from bodycraft.vector import (  # noqa: E402
    VECTOR_TOP_K,
    HashEmbedder,
    VectorIndex,
    VectorSearch,
    VectorsMissing,
    embed_chunks,
    embed_text,
    make_embedder,
)

from conftest import CORPUS, REPO_CONFIG  # noqa: E402

SRC = str(Path(__file__).resolve().parents[1] / "src")


def chunk_count(conn):
    return conn.execute("SELECT COUNT(*) FROM file_chunks").fetchone()[0]


def file_id(conn, path):
    return conn.execute("SELECT file_id FROM files WHERE rel_path = ?", (path,)).fetchone()[0]


def test_hash_embedder_gives_unit_vectors_that_do_not_depend_on_string_hashing():
    vectors = HashEmbedder().encode_texts(["持久卷的访问模式", "Pod 内存限制", ""])
    assert np.allclose(np.linalg.norm(vectors[:2], axis=1), 1.0)
    assert not vectors[2].any()  # nothing to hash: the zero vector, cosine 0 with everything
    code = (
        "from bodycraft.vector import HashEmbedder\n"
        "print(HashEmbedder().encode_texts(['持久卷的访问模式 maxSurge'])[0].tobytes().hex())\n"
    )
    seen = set()
    for seed in ("0", "1", "2"):
        env = dict(os.environ, PYTHONHASHSEED=seed, PYTHONPATH=SRC)
        seen.add(subprocess.run([sys.executable, "-c", code], env=env, capture_output=True, text=True, check=True).stdout)
    assert len(seen) == 1


def test_embed_stores_a_current_vector_for_every_chunk_once(indexed):
    stats = embed_chunks(indexed, HashEmbedder())
    assert stats.embedded == chunk_count(indexed) and stats.current == 0
    again = embed_chunks(indexed, HashEmbedder())
    assert again.embedded == 0 and again.current == chunk_count(indexed)
    meta = dict(indexed.execute("SELECT key, value FROM vector_meta").fetchall())
    assert meta["embedder"] == "hash-256" and meta["dim"] == "256" and meta["text"] == "section-title+chunk"


def test_vectors_of_two_embedders_never_mix(indexed):
    embed_chunks(indexed, HashEmbedder())
    with pytest.raises(ValueError, match="--replace"):
        embed_chunks(indexed, HashEmbedder(64))
    stats = embed_chunks(indexed, HashEmbedder(64), replace=True)
    assert stats.embedded == chunk_count(indexed)
    assert VectorIndex.load(indexed).embedder_name == "hash-64"
    with pytest.raises(ValueError, match="not hash-256"):
        VectorSearch(VectorIndex.load(indexed), HashEmbedder())


def test_a_changed_chunk_needs_a_new_vector_before_the_path_runs(indexed):
    with pytest.raises(VectorsMissing, match="no vectors"):
        VectorIndex.load(indexed)
    embed_chunks(indexed, HashEmbedder())
    with indexed:
        indexed.execute("UPDATE file_chunks SET chunk_text = chunk_text || ' 改' WHERE chunk_id = 1")
    with pytest.raises(VectorsMissing, match="1 of"):
        VectorIndex.load(indexed)
    assert embed_chunks(indexed, HashEmbedder()).embedded == 1
    VectorIndex.load(indexed)


def test_reindexing_deletes_the_vectors_of_replaced_chunks(indexed):
    embed_chunks(indexed, HashEmbedder())
    ingest_corpus(indexed, CORPUS)  # every file's chunks are deleted and inserted again
    assert indexed.execute("SELECT COUNT(*) FROM chunk_vectors").fetchone()[0] == 0
    with pytest.raises(VectorsMissing):
        VectorIndex.load(indexed)


def test_a_file_scores_its_best_chunk(indexed):
    embed_chunks(indexed, HashEmbedder())
    index = VectorIndex.load(indexed)
    chunk_id, fid, text, title = indexed.execute(
        "SELECT c.chunk_id, c.file_id, c.chunk_text, s.section_title FROM file_chunks c "
        "LEFT JOIN section_index s ON s.section_id = c.section_id ORDER BY c.chunk_id DESC LIMIT 1"
    ).fetchone()
    query = HashEmbedder().encode_texts([embed_text(title, text)])[0]
    scores = index.file_scores(query)
    assert scores[fid] == pytest.approx(1.0)  # the chunk itself is in that file
    assert max(scores, key=scores.get) == fid
    rates = index.top_rates(query, top_k=2)
    assert len(rates) <= 2 and all(0.0 < r <= 1.0 for r in rates.values())
    assert VECTOR_TOP_K == 100


def test_the_rate_runs_from_the_best_file_down_to_the_first_one_below_the_cut():
    index = VectorIndex("test", np.eye(4), np.arange(4), [1, 2, 3, 4], {1: "a.md", 2: "b.md", 3: "c.md", 4: "d.md"})
    query = np.array([0.8, 0.6, 0.5, 0.2]) / np.linalg.norm([0.8, 0.6, 0.5, 0.2])
    cos = dict(zip([1, 2, 3, 4], query.tolist()))
    rates = index.top_rates(query, top_k=2)
    assert rates == pytest.approx({1: 1.0, 2: (cos[2] - cos[3]) / (cos[1] - cos[3])})  # the floor is c.md
    assert index.top_rates(query, top_k=4) == pytest.approx({f: c / cos[1] for f, c in cos.items()})  # none below: 0
    flat = VectorIndex("test", np.ones((3, 1)), np.arange(3), [1, 2, 3], {1: "a.md", 2: "b.md", 3: "c.md"})
    assert flat.top_rates(np.ones(1), top_k=2) == {}  # every file alike: nothing stands out
    assert index.top_rates(-query, top_k=2) == {}  # nothing has a positive cosine


def test_retrieve_adds_files_only_the_vector_path_found(indexed):
    memory = file_id(indexed, "tasks/configure-memory-limits.md")
    volume = file_id(indexed, "concepts/storage/持久卷.md")
    _, matches = retrieve(indexed, ["没有这个词"], vector_rates={memory: 0.4})
    assert [(m.rel_path, m.rates["vector"], m.hit_paths) for m in matches] == [
        ("tasks/configure-memory-limits.md", 0.4, ["vector"])
    ]
    _, plain = retrieve(indexed, ["持久卷"])
    _, both = retrieve(indexed, ["持久卷"], vector_rates={memory: 0.4, volume: 0.9})
    by_path = {m.rel_path: m for m in both}
    assert by_path["concepts/storage/持久卷.md"].rates["vector"] == 0.9
    for m in plain:  # the literal rates do not move
        assert {d: r for d, r in by_path[m.rel_path].rates.items() if d != "vector"} == {
            d: r for d, r in m.rates.items() if d != "vector"
        }
    assert "tasks/configure-memory-limits.md" in by_path and len(both) == len(plain) + (
        "tasks/configure-memory-limits.md" not in {m.rel_path for m in plain}
    )


def test_adding_vectors_leaves_every_literal_system_as_it_was(indexed):
    embed_chunks(indexed, HashEmbedder())
    vectors = VectorSearch.load(indexed)
    config = replace(load_config(REPO_CONFIG), segmenter="bigram")
    qs = [
        LabelledQuestion("q1", "term", "持久卷的访问模式", True, {"concepts/storage/持久卷.md": 2.0}),
        LabelledQuestion("q2", "howto", "怎么限制容器的内存", True, {"tasks/configure-memory-limits.md": 2.0}),
    ]
    before = evaluate(indexed, qs, config, unit_shares=(0.5,), fusions=[("section", "fts")])
    after = evaluate(
        indexed, qs, config, unit_shares=(0.5,), fusions=[("section", "fts"), ("section", "fts", "vector")],
        vectors=vectors, vector_queries=["instruction", "plain"],
    )
    old = {(r.system, r.unit_share): r for r in before}
    new = {(r.system, r.unit_share): r for r in after}
    for key, run in old.items():
        assert new[key].per_question == run.per_question and new[key].first_hit == run.first_hit
    assert {("vector", None), ("vector:plain", None), ("weights+vector", 0.5), ("rrf:section+fts+vector", 0.5)} <= set(new)
    names = [r.system for r in after]
    assert names.index("fts") < names.index("vector") < names.index("vector:plain") < names.index("rrf")


def test_fusions_can_include_the_vector_path_only_when_asked():
    assert len(fusion_subsets(("file_name", "file_path", "section", "fts", "vector"))) == 25
    assert ("section", "fts", "vector") in parse_fusions(["section,fts,vector"], ("file_name", "file_path", "section", "fts", "vector"))
    with pytest.raises(ValueError, match="needs --vector"):
        parse_fusions(["section,vector"])


def test_search_runs_the_vector_path_when_the_weights_file_turns_it_on(indexed, tmp_path):
    config = replace(load_config(REPO_CONFIG), vector=True)
    with pytest.raises(ValueError, match="no vectors were given"):
        search(indexed, "持久卷", config, log=False)
    embed_chunks(indexed, HashEmbedder())
    result = search(indexed, "持久卷的访问模式", config, log=False, vectors=VectorSearch.load(indexed))
    assert result.vector and result.results[0].rel_path == "concepts/storage/持久卷.md"
    assert any(f.rates["vector"] > 0 for f in result.results)
    assert result.config_digest != load_config(REPO_CONFIG).digest


def test_a_model_other_than_the_default_must_be_pinned():
    with pytest.raises(ValueError, match="pin a revision"):
        make_embedder("some/other-model")
    assert make_embedder("hash").name == "hash-256" and make_embedder("hash-32").dim == 32


def test_switching_the_vector_path_off_weights_plus_vector_gives_back_the_weights(indexed):
    embed_chunks(indexed, HashEmbedder())
    vectors = VectorSearch.load(indexed)
    config = replace(load_config(REPO_CONFIG), segmenter="bigram")
    qs = [
        LabelledQuestion("q1", "term", "持久卷的访问模式", True, {"concepts/storage/持久卷.md": 2.0}),
        LabelledQuestion("q2", "howto", "怎么限制容器的内存", True, {"tasks/configure-memory-limits.md": 2.0}),
    ]
    runs = {r.system: r for r in evaluate(indexed, qs, config, unit_shares=(0.5,), vectors=vectors, ablate=True)}
    assert sum(1 for name in runs if ablation_of(name)) == 8 + 9
    assert runs["weights+vector-vector"].per_question == runs["weights"].per_question
    assert runs["weights+vector-vector"].first_hit == runs["weights"].first_hit
