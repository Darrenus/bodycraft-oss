import io
import json

import pytest

from bodycraft.cli import main

from conftest import CORPUS, REPO_CONFIG


def run(*argv, stdin=""):
    out = io.StringIO()
    code = main(list(argv), out=out, stdin=io.StringIO(stdin))
    return code, out.getvalue()


def test_index_then_search(tmp_path):
    db = str(tmp_path / "index.db")
    code, out = run("index", str(CORPUS), "--db", db)
    assert code == 0 and "indexed 6 files" in out

    code, out = run("search", "持久卷的访问模式", "--db", db)
    assert code == 0
    assert "concepts/storage/持久卷.md" in out
    assert "weights  " in out and "winner" in out


def test_json_output(tmp_path):
    db = str(tmp_path / "index.db")
    run("index", str(CORPUS), "--db", db)
    code, out = run("search", "OOMKilled", "--db", db, "--json", "--no-log")
    payload = json.loads(out)
    assert code == 0
    assert payload["search_id"] is None
    assert payload["results"][0]["path"] == "tasks/configure-memory-limits.md"
    assert set(payload["results"][0]["contributions"]) >= {"file_name", "fts", "vector"}


def test_queries_from_stdin(tmp_path):
    db = str(tmp_path / "index.db")
    run("index", str(CORPUS), "--db", db)
    code, out = run("search", "--db", db, "--no-log", stdin="Pod\n\nDeployment\n")
    assert code == 0
    assert out.count("query    ") == 2


def test_missing_index_is_reported(tmp_path):
    code, out = run("search", "Pod", "--db", str(tmp_path / "missing.db"))
    assert code == 2 and "no index" in out


def test_labels_summary_and_path_check(tmp_path):
    db = str(tmp_path / "index.db")
    run("index", str(CORPUS), "--db", db)
    good = tmp_path / "labels.md"
    good.write_text("## q01 · term · [x] confirmed\n持久卷？\n- 2 concepts/storage/持久卷.md\n", encoding="utf-8")
    code, out = run("labels", str(good), "--db", db)
    assert code == 0 and "1 questions, 1 confirmed" in out and "every labelled path" in out

    good.write_text("## q01 · term · [x] confirmed\n持久卷？\n- 2 nope.md\n", encoding="utf-8")
    code, out = run("labels", str(good), "--db", db)
    assert code == 1 and "nope.md is not in the index" in out


def test_labels_format_problems_exit_nonzero(tmp_path):
    bad = tmp_path / "labels.md"
    bad.write_text("## q01 · term · [x] confirmed\n问题\n- two nope.md\n", encoding="utf-8")
    code, out = run("labels", str(bad))
    assert code == 1 and "problem" in out


LABELS = (
    "## q01 · term · [x] confirmed\n持久卷的访问模式\n- 2 concepts/storage/持久卷.md\n\n"
    "## q02 · identifier · [x] confirmed\nmaxSurge\n- 2 concepts/workloads/deployment.md\n\n"
    "## q03 · howto · [x] confirmed\n怎么限制容器的内存\n- 2 tasks/configure-memory-limits.md\n\n"
    "## q04 · howto · [x] confirmed\n怎么限制容器的 CPU\n- 2 tasks/configure-cpu-limits.md\n"
)


def test_split_once_then_eval(tmp_path):
    db = str(tmp_path / "index.db")
    run("index", str(CORPUS), "--db", db)
    labels, split = tmp_path / "labels.md", tmp_path / "split.json"
    labels.write_text(LABELS, encoding="utf-8")

    code, out = run("split", str(labels), "--out", str(split), "--seed", "5")
    assert code == 0 and "split 4 confirmed questions with seed 5: tuning 2, heldout 2" in out
    code, out = run("split", str(labels), "--out", str(split), "--seed", "6")
    assert code == 1 and "never replaced" in out

    code, out = run("eval", str(labels), "--split", str(split), "--db", db, "--unit-share", "0,1", "--detail")
    assert code == 0
    assert "# Evaluation: tuning half" in out and "2 questions in this half" in out
    assert "| weights | 0.5 |" in out and "| file_name | – |" in out and "W/T/L" in out
    assert str(tmp_path) not in out  # reports may be published: no absolute paths
    assert "## Best unit_share on this half" in out and "## Per question" in out

    code, out = run("eval", str(labels), "--split", str(split), "--db", db, "--half", "heldout")
    assert code == 0 and "Nothing is to be chosen from them" in out and "Best unit_share" not in out


def test_eval_refuses_labels_changed_after_the_split(tmp_path):
    db = str(tmp_path / "index.db")
    run("index", str(CORPUS), "--db", db)
    labels, split = tmp_path / "labels.md", tmp_path / "split.json"
    labels.write_text(LABELS, encoding="utf-8")
    run("split", str(labels), "--out", str(split), "--seed", "5")
    labels.write_text(LABELS.replace("- 2 tasks/configure-cpu-limits.md", "- 1 tasks/configure-cpu-limits.md"), encoding="utf-8")
    code, out = run("eval", str(labels), "--split", str(split), "--db", db)
    assert code == 1 and "labels are frozen once split" in out


def test_split_can_be_extended_with_questions_confirmed_later(tmp_path):
    db = str(tmp_path / "index.db")
    run("index", str(CORPUS), "--db", db)
    labels, split, split2 = tmp_path / "labels.md", tmp_path / "split.json", tmp_path / "split-2.json"
    extra = (
        "\n## q05 · paraphrase · [ ] confirmed\n容器内存不够被杀\n- 2 tasks/configure-memory-limits.md\n"
        "\n## q06 · paraphrase · [ ] confirmed\n容器 CPU 不够用\n- 2 tasks/configure-cpu-limits.md\n"
    )
    labels.write_text(LABELS + extra, encoding="utf-8")
    run("split", str(labels), "--out", str(split), "--seed", "5")
    code, out = run("split", str(labels), "--extend", str(split), "--out", str(split2), "--seed", "6")
    assert code == 2 and "beyond those already split" in out  # drafts are not split

    labels.write_text(LABELS + extra.replace("[ ]", "[x]"), encoding="utf-8")
    code, out = run("eval", str(labels), "--split", str(split), "--db", db, "--unit-share", "0.5")
    assert code == 0 and "2 confirmed questions are not in this split" in out
    code, out = run("split", str(labels), "--extend", str(split), "--out", str(split2), "--seed", "6")
    assert code == 0 and "split 6 confirmed questions" in out and "kept 4 questions from split.json" in out
    code, out = run("eval", str(labels), "--split", str(split2), "--db", db, "--unit-share", "0.5")
    assert code == 0 and "3 questions in this half" in out and "extends `split.json`" in out
    assert "not in this split" not in out
    code, out = run("eval", str(labels), "--split", str(split2), "--db", db, "--unit-share", "0.5", "--only-new")
    assert code == 0 and "1 questions in this half" in out and "added after `split.json`" in out
    code, out = run("eval", str(labels), "--split", str(split), "--db", db, "--only-new")
    assert code == 2 and "--extend" in out
    split3 = tmp_path / "split-3.json"
    code, out = run("split", str(labels), "--extend", str(split), "--out", str(split3), "--seed", "6", "--into", "heldout")
    assert code == 0 and "tuning 2, heldout 4" in out
    code, out = run("eval", str(labels), "--split", str(split3), "--half", "heldout", "--db", db, "--unit-share", "0.5", "--only-new")
    assert code == 0 and "2 questions in this half" in out
    code, out = run("split", str(labels), "--out", str(tmp_path / "s.json"), "--seed", "6", "--into", "heldout")
    assert code == 2 and "--into needs --extend" in out


def test_eval_can_compare_segmenters(tmp_path):
    import pytest

    pytest.importorskip("jieba")
    db = str(tmp_path / "index.db")
    run("index", str(CORPUS), "--db", db)
    labels, split = tmp_path / "labels.md", tmp_path / "split.json"
    labels.write_text(LABELS, encoding="utf-8")
    run("split", str(labels), "--out", str(split), "--seed", "5")
    code, out = run("eval", str(labels), "--split", str(split), "--db", db, "--unit-share", "0.5", "--segmenter", "bigram")
    assert code == 0
    assert "compared: jieba, bigram" in out and "| segmenter |" in out  # the configured one comes first
    assert "| weights | 0.5 | bigram |" in out and "weights (bigram)" in out
    assert "## Segmenters compared" in out and "bigram vs jieba (W/T/L)" in out


def test_eval_can_fuse_chosen_paths(tmp_path):
    db = str(tmp_path / "index.db")
    run("index", str(CORPUS), "--db", db)
    labels, split = tmp_path / "labels.md", tmp_path / "split.json"
    labels.write_text(LABELS, encoding="utf-8")
    run("split", str(labels), "--out", str(split), "--seed", "5")
    code, out = run("eval", str(labels), "--split", str(split), "--db", db, "--unit-share", "0.5", "--rrf-paths", "all")
    assert code == 0 and "## Rank fusion over chosen paths" in out and "| section+fts | 0.5 |" in out
    assert "Best on this half:" in out and "| rrf:" not in out  # kept out of the main table
    code, out = run("eval", str(labels), "--split", str(split), "--db", db, "--half", "heldout", "--rrf-paths", "section,fts")
    assert code == 0 and "| section+fts |" in out and "Best on this half" not in out
    code, out = run("eval", str(labels), "--split", str(split), "--db", db, "--rrf-paths", "fts")
    assert code == 2 and "at least two" in out


def test_eval_can_switch_each_component_off(tmp_path):
    db = str(tmp_path / "index.db")
    run("index", str(CORPUS), "--db", db)
    labels, split = tmp_path / "labels.md", tmp_path / "split.json"
    labels.write_text(LABELS, encoding="utf-8")
    run("split", str(labels), "--out", str(split), "--seed", "5")
    base = ("eval", str(labels), "--split", str(split), "--db", db, "--unit-share", "0,1")
    code, out = run(*base, "--ablate", "--pair", "weights-file_path@0.5,weights@0.5")
    assert code == 0, out
    assert "## Ablation (unit_share 0.5)" in out and "| weights | fts | path | " in out
    assert "| weights | precise | profile | " in out and "| weights-fts |" not in out.split("## Ablation")[0]
    assert "| weights-fts u=" not in out and "| weights-file_path u=0.5 | weights u=0.5 |" in out
    code, out = run(*base, "--pair", "weights-fts@0.5,weights@0.5")
    assert code == 2 and "no system 'weights-fts'" in out


def test_embed_then_eval_and_search_with_the_vector_path(tmp_path):
    pytest.importorskip("numpy")
    db = str(tmp_path / "index.db")
    run("index", str(CORPUS), "--db", db)
    labels, split = tmp_path / "labels.md", tmp_path / "split.json"
    labels.write_text(LABELS, encoding="utf-8")
    run("split", str(labels), "--out", str(split), "--seed", "5")
    base = ("eval", str(labels), "--split", str(split), "--db", db, "--unit-share", "0.5")

    code, out = run(*base, "--vector")
    assert code == 2 and "no vectors" in out
    code, out = run("embed", "--db", db, "--model", "hash")
    assert code == 0 and "embedded" in out and "hash-256" in out
    code, out = run("embed", "--db", db, "--model", "hash")
    assert code == 0 and "embedded 0 chunks" in out and "already current" in out
    code, out = run("embed", "--db", db, "--model", "hash-64")
    assert code == 1 and "--replace" in out

    pairs = ("--pair", "vector:plain,vector", "--pair", "rrf:section+fts+vector@0.5,weights@0.5")
    code, out = run(*base, "--vector", "--vector-query", "plain", "--rrf-paths", "section,fts,vector", *pairs)
    assert code == 0, out
    assert "- vectors: `hash-256`" in out and "question form instruction (also run: plain)" in out
    assert "| vector | – |" in out and "| vector:plain | – |" in out and "| weights+vector | 0.5 |" in out
    assert "| section+fts+vector | 0.5 |" in out
    assert "## Pairs compared" in out and "| vector:plain | vector |" in out
    assert "| rrf:section+fts+vector u=0.5 | weights u=0.5 |" in out
    code, out = run(*base, "--vector", "--pair", "vector:plain,vector")  # plain was not asked for
    assert code == 2 and "no system 'vector:plain'" in out
    code, out = run(*base, "--pair", "weights+vector@0.5,weights@0.5")
    assert code == 2 and "no system 'weights+vector'" in out
    code, out = run(*base, "--rrf-paths", "section,vector")
    assert code == 2 and "needs --vector" in out
    code, out = run(*base, "--vector-query", "plain")
    assert code == 2 and "needs --vector" in out

    config = tmp_path / "weights.json"
    raw = json.loads(REPO_CONFIG.read_text(encoding="utf-8"))
    config.write_text(json.dumps({**raw, "vector": True}), encoding="utf-8")
    code, out = run("search", "持久卷的访问模式", "--db", db, "--config", str(config), "--no-log")
    assert code == 0 and " vec  file" in out and "the graph path is off in this weights file and contributes 0" in out
    empty = str(tmp_path / "empty.db")
    run("index", str(CORPUS), "--db", empty)
    code, out = run("search", "持久卷", "--db", empty, "--config", str(config), "--no-log")
    assert code == 2 and "no vectors" in out


def test_tune_writes_weights_files_once_and_eval_scores_them(tmp_path):
    pytest.importorskip("numpy")
    db = str(tmp_path / "index.db")
    run("index", str(CORPUS), "--db", db)
    labels, split = tmp_path / "labels.md", tmp_path / "split.json"
    labels.write_text(LABELS, encoding="utf-8")
    run("split", str(labels), "--out", str(split), "--seed", "5")
    prefix = str(tmp_path / "search" / "literal")
    tune = ("tune", str(labels), "--split", str(split), "--db", db, "--paths", "literal", "--seeds", "1,2",
            "--random", "8", "--population", "4", "--generations", "2", "--folds", "2", "--bar", "section,fts@1",
            "--out", prefix)
    code, out = run(*tune)
    assert code == 0, out
    assert "# Weight search: literal paths, tuning half" in out and "## Cross-validated estimate" in out
    assert "| configured weights |" in out and "| rrf:section+fts@1 |" in out and "Chosen: seed" in out
    best = json.loads((tmp_path / "search" / "literal-best.json").read_text(encoding="utf-8"))
    assert best["vector"] is False and "bodycraft tune" in best["_note"]
    assert (tmp_path / "search" / "literal-seed1.json").exists() and (tmp_path / "search" / "literal-seed2.json").exists()
    code, out = run(*tune)
    assert code == 2 and "refusing to overwrite" in out

    share = best["params"]["unit_share"]
    code, out = run("eval", str(labels), "--split", str(split), "--db", db, "--unit-share", "0.5",
                    "--weights", f"searched={prefix}-best.json", "--pair", "weights:searched,weights@0.5")
    assert code == 0, out
    assert "| weights:searched | – |" in out and "- other weights: `searched`" in out
    assert f"unit_share {share:g}" in out and "| weights:searched | weights u=0.5 |" in out
    code, out = run("eval", str(labels), "--split", str(split), "--db", db, "--weights", "Bad_Name=x.json")
    assert code == 2 and "NAME=PATH" in out
    code, out = run("eval", str(labels), "--split", str(split), "--db", db, "--weights", f"a={prefix}-best.json",
                    "--weights", f"a={prefix}-seed1.json")
    assert code == 2 and "each name once" in out
    vector_file = tmp_path / "vector.json"
    vector_file.write_text(json.dumps({**best, "vector": True}), encoding="utf-8")
    code, out = run("eval", str(labels), "--split", str(split), "--db", db, "--weights", f"v={vector_file}")
    assert code == 2 and "run with --vector" in out
    code, out = run(*tune[:-1], str(tmp_path / "other"), "--folds", "9")
    assert code == 2 and "folds" in out


GRAPH_LABELS = (
    "## q01 · term · [x] confirmed\n持久卷是什么\n- 2 concepts/storage/persistent-volumes.md\n\n"
    "## q02 · howto · [x] confirmed\nHPA 怎么扩缩\n- 2 concepts/workloads/autoscaling/horizontal-pod-autoscale.md\n\n"
    "## q03 · term · [x] confirmed\nPod 是什么\n- 2 concepts/workloads/pods/_index.md\n\n"
    "## q04 · howto · [x] confirmed\n怎么用 GVR\n- 2 reference/glossary/group-version-resource.md\n"
)


def test_graph_then_eval_and_search_with_the_graph_path(tmp_path):
    from test_graph import write_corpus

    corpus = write_corpus(tmp_path / "docs")
    db = str(tmp_path / "graph.db")
    code, out = run("graph", str(corpus), "--db", db)
    assert code == 2 and "no index" in out
    run("index", str(corpus), "--db", db)
    labels, split = tmp_path / "labels.md", tmp_path / "split.json"
    labels.write_text(GRAPH_LABELS, encoding="utf-8")
    run("split", str(labels), "--out", str(split), "--seed", "5")
    base = ("eval", str(labels), "--split", str(split), "--db", db, "--unit-share", "0.5")

    code, out = run(*base, "--graph")
    assert code == 2 and "no entity graph" in out
    code, out = run(*base, "--rrf-paths", "section,graph")
    assert code == 2 and "needs --graph" in out
    code, out = run("graph", str(tmp_path / "nowhere"), "--db", db)
    assert code == 1 and "not a directory" in out

    code, out = run("graph", str(corpus), "--db", db)
    assert code == 0, out
    assert "entities      4 glossary entries" in out and "unknown tags  2: gvr, no-such-term" in out
    assert "no home page  1 entries" in out

    code, out = run(*base, "--graph", "--rrf-paths", "section,fts,graph", "--ablate", "--pair", "weights+graph@0.5,weights@0.5")
    assert code == 0, out
    assert "- graph: 4 linked entities" in out
    assert "| graph | – |" in out and "| weights+graph | 0.5 |" in out and "| section+fts+graph | 0.5 |" in out
    assert "| weights+graph | graph | path | " in out and "| weights+graph u=0.5 | weights u=0.5 |" in out

    config = tmp_path / "graph-on.json"
    config.write_text(json.dumps({**json.loads(REPO_CONFIG.read_text(encoding="utf-8")), "graph": True}), encoding="utf-8")
    code, out = run("search", "持久卷", "--db", db, "--config", str(config), "--no-log")
    assert code == 0 and "grph  file" in out and "the vector path is off in this weights file and contributes 0" in out
    code, out = run("search", "持久卷", "--db", db, "--no-log")
    assert code == 0 and "grph" not in out and "the vector path and the graph path are off" in out
