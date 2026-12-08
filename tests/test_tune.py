import json
from dataclasses import replace

import pytest

np = pytest.importorskip("numpy")

from bodycraft.config import load_config, parse_config  # noqa: E402
from bodycraft.evaluate import evaluate  # noqa: E402
from bodycraft.labels import LabelledQuestion  # noqa: E402
from bodycraft.tune import (  # noqa: E402
    STEP,
    TOTAL,
    SearchSettings,
    collect,
    config_weights,
    cross_validate,
    full_weights,
    make_folds,
    parse_bar,
    parse_seeds,
    round_profile,
    score_questions,
    search,
    weights_file,
)
from bodycraft.vector import HashEmbedder, VectorSearch, embed_chunks  # noqa: E402

from conftest import REPO_CONFIG  # noqa: E402

QUESTIONS = [
    LabelledQuestion("q1", "term", "持久卷的访问模式", True, {"concepts/storage/持久卷.md": 2.0}),
    LabelledQuestion("q2", "identifier", "maxSurge", True, {"concepts/workloads/deployment.md": 2.0}),
    LabelledQuestion("q3", "howto", "怎么限制容器的内存", True, {"tasks/configure-memory-limits.md": 2.0}),
    LabelledQuestion("q4", "howto", "怎么限制容器的 CPU", True, {"tasks/configure-cpu-limits.md": 2.0, "concepts/storage/持久卷.md": 1.0}),
    LabelledQuestion("q5", "term", "Deployment 滚动更新", True, {"concepts/workloads/deployment.md": 2.0}),
]
SMALL = SearchSettings(random=12, population=6, generations=4)


def per_question(run):
    return {q: m["ndcg@10"] for q, m in run.per_question.items()}


@pytest.fixture()
def bigram():
    return replace(load_config(REPO_CONFIG), segmenter="bigram")


def test_the_fast_scorer_agrees_with_the_evaluation_question_by_question(indexed, bigram):
    embed_chunks(indexed, HashEmbedder())
    vectors = VectorSearch.load(indexed)
    cands = collect(indexed, QUESTIONS, bigram, vectors)
    runs = evaluate(indexed, QUESTIONS, bigram, vectors=vectors)
    weights = config_weights(bigram)
    for share in (0.0, 0.5, 1.0):
        literal = next(r for r in runs if r.system == "weights" and r.unit_share == share)
        both = next(r for r in runs if r.system == "weights+vector" and r.unit_share == share)
        assert score_questions(cands.blocks[("literal", share)], weights, QUESTIONS, range(5)) == per_question(literal)
        assert score_questions(cands.blocks[("vector", share)], weights, QUESTIONS, range(5)) == per_question(both)


def test_profiles_are_rounded_to_steps_that_sum_to_six():
    for row in ([1, 1, 1], [0.2, 3.3333333, 9.1], [0, 0, 0], [1e-9, 2, 0]):
        rounded = round_profile(np.array(row, dtype=float))
        assert all(w >= 0 for w in rounded)
        assert sum(round(w / STEP) for w in rounded) == round(TOTAL / STEP)
        assert all(abs(w / STEP - round(w / STEP)) < 1e-9 for w in rounded)
    assert round_profile(np.array([0.0, 0.0])) == (3.0, 3.0)  # nothing to scale: equal weights


def test_a_search_is_repeatable_and_its_weights_file_scores_what_it_reported(indexed, bigram, tmp_path):
    cands = collect(indexed, QUESTIONS, bigram)
    chosen, runs = search(cands, "literal", [1, 2], SMALL)
    again, _ = search(cands, "literal", [1, 2], SMALL)
    assert chosen == again and [r.seed for r in runs] == [1, 2]
    assert chosen.fitness == max(r.fitness for r in runs)
    assert chosen.fitness >= chosen.random_best
    base = json.loads(REPO_CONFIG.read_text(encoding="utf-8"))
    raw = weights_file({**base, "segmenter": "bigram"}, chosen.best, "literal", cands.shares, "test")
    assert raw["vector"] is False and raw["_note"] == "test"
    for profile in raw["profiles"].values():
        assert profile["scores"]["vector"] == 0.0 and profile["scores"]["graph"] == 0.0
        assert sum(profile["scores"].values()) == pytest.approx(TOTAL)
    path = tmp_path / "searched.json"
    path.write_text(json.dumps(raw), encoding="utf-8")
    written = load_config(path)
    share = written.params["unit_share"]
    run = next(r for r in evaluate(indexed, QUESTIONS, written, unit_shares=(share,)) if r.system == "weights")
    assert sum(per_question(run).values()) / len(QUESTIONS) == pytest.approx(chosen.fitness, abs=1e-12)
    # the full weights the search scored are the file's weights
    assert np.array_equal(full_weights(chosen.best, ("file_name", "file_path", "section", "fts")), config_weights(written))


def test_the_vector_search_writes_a_file_that_turns_the_vector_path_on(indexed, bigram):
    embed_chunks(indexed, HashEmbedder())
    cands = collect(indexed, QUESTIONS, bigram, VectorSearch.load(indexed))
    chosen, _ = search(cands, "vector", [3], SMALL)
    base = json.loads(REPO_CONFIG.read_text(encoding="utf-8"))
    raw = weights_file(base, chosen.best, "vector", cands.shares, "test")
    config = parse_config(raw)
    assert config.vector and config.digest != load_config(REPO_CONFIG).digest
    assert all(config.profiles[p]["graph"] == 0.0 for p in config.profiles)


def test_folds_are_dealt_by_kind_with_groups_kept_whole():
    questions = [LabelledQuestion(f"q{n}", kind, "?", True, {"a.md": 1.0}) for n, kind in
                 enumerate(["term"] * 4 + ["howto"] * 4 + ["paraphrase"] * 4, 1)]
    folds = make_folds(questions, 3, seed=7, together=[["q1", "q9"], ["q5", "q13"]])  # q13 is not a question here
    assert sorted(q for f in folds for q in f) == sorted(q.qid for q in questions)
    assert any({"q1", "q9"} <= set(f) for f in folds)
    assert max(map(len, folds)) - min(map(len, folds)) <= 1
    for kind in ("term", "howto", "paraphrase"):
        counts = [sum(1 for q in f if questions[int(q[1:]) - 1].qtype == kind) for f in folds]
        assert max(counts) - min(counts) <= 1
    assert make_folds(questions, 3, seed=7, together=[["q1", "q9"]]) == make_folds(questions, 3, seed=7, together=[["q1", "q9"]])
    with pytest.raises(ValueError):
        make_folds(questions, 1, seed=7)


def test_cross_validation_scores_each_question_with_weights_that_never_saw_it(indexed, bigram):
    cands = collect(indexed, QUESTIONS, bigram, bars=[(("section", "fts"), 1.0)])
    assert set(cands.fusion["rrf:section+fts@1"]) == {q.qid for q in QUESTIONS}
    folds = make_folds(QUESTIONS, 2, seed=1)
    results = cross_validate(cands, "literal", folds, [1], SMALL)
    assert sorted(q for r in results for q in r.test_scores) == sorted(q.qid for q in QUESTIONS)
    for fold, result in zip(folds, results):
        assert set(result.test_scores) == set(fold)
        train = [i for i, q in enumerate(QUESTIONS) if q.qid not in fold]
        alone, _ = search(cands, "literal", [1], SMALL, train)
        assert alone == result.chosen  # the same search, run on the other fold only


def test_seeds_and_bars_are_checked():
    assert parse_seeds("1, 2,3") == [1, 2, 3]
    for bad in ("", "1,,2", "a", "1,1"):
        with pytest.raises(ValueError):
            parse_seeds(bad)
    assert parse_bar("fts,section@1", "literal") == (("section", "fts"), 1.0)
    for spec, paths in (("section,vector@1", "literal"), ("section@1", "literal"), ("section,fts", "literal"), ("section,fts@0.3", "literal")):
        with pytest.raises(ValueError):
            parse_bar(spec, paths)
