from dataclasses import replace

import pytest

from bodycraft.config import DIMENSIONS, load_config
from bodycraft.evaluate import (
    LITERAL_PATHS,
    RRF_K,
    VECTOR_PATHS,
    ablation_of,
    ablation_systems,
    SplitError,
    best_share,
    check_split,
    evaluate,
    ALL_FUSIONS,
    best_fusion,
    extend_split,
    first_relevant,
    parse_fusions,
    check_pairs,
    parse_pairs,
    share_free,
    load_split,
    make_split,
    parse_unit_shares,
    rank_by_path,
    rrf,
    save_split,
    sign_test_p,
    split_ids,
)
from bodycraft.labels import LabelledQuestion, labels_digest, load_labels, parse_labels
from bodycraft.retrieve import FileMatch

from conftest import REPO_CONFIG

EVAL_SET = REPO_CONFIG.parents[1] / "eval" / "k8s-zh"


def question(qid, qtype="term", confirmed=True, gains=None, text="Pod？"):
    return LabelledQuestion(qid, qtype, text, confirmed, gains or {"a.md": 2.0})


def match(path, **rates):
    return FileMatch(0, path, {dim: rates.get(dim, 0.0) for dim in DIMENSIONS})


def test_split_is_stratified_disjoint_and_repeatable():
    questions = (
        [question(f"t{i}", "term") for i in range(5)]
        + [question(f"h{i}", "howto") for i in range(4)]
        + [question("draft", "howto", confirmed=False)]
    )
    split = make_split(questions, seed=7)
    tuning, heldout = split.halves["tuning"], split.halves["heldout"]
    assert sorted(tuning + heldout) == sorted(q.qid for q in questions if q.confirmed)
    assert not set(tuning) & set(heldout)
    assert sum(q.startswith("h") for q in tuning) == 2
    assert sum(q.startswith("t") for q in tuning) in (2, 3)
    assert make_split(questions, seed=7) == split


def test_odd_sized_types_tip_to_alternate_halves():
    questions = [question(f"a{i}", "term") for i in range(3)] + [question(f"b{i}", "howto") for i in range(3)]
    split = make_split(questions, seed=1)
    assert len(split.halves["tuning"]) == len(split.halves["heldout"]) == 3


def test_groups_stay_in_one_half_and_types_stay_balanced():
    questions = [question(f"h{i}", "howto") for i in range(6)] + [question(f"p{i}", "paraphrase") for i in range(6)]
    split = make_split(questions, seed=2, together=[["h0", "p0"], ["h1", "p1"]])
    for group in (["h0", "p0"], ["h1", "p1"]):
        assert any(set(group) <= set(ids) for ids in split.halves.values())
    for ids in split.halves.values():
        assert sum(q.startswith("h") for q in ids) == 3 and sum(q.startswith("p") for q in ids) == 3
    assert split.together == [["h0", "p0"], ["h1", "p1"]]


def test_groups_must_name_distinct_confirmed_questions():
    questions = [question("a"), question("b"), question("c", confirmed=False)]
    with pytest.raises(ValueError, match="not confirmed"):
        make_split(questions, seed=1, together=[["a", "c"]])
    with pytest.raises(ValueError, match="more than one group"):
        make_split(questions, seed=1, together=[["a", "b"], ["b", "a"]])


def test_digest_covers_confirmed_labels_only():
    text = (
        "# header\n## q01 · term · [x] confirmed\n持久卷？\n- 2 a.md 标题\n"
        "## q02 · term · [ ] confirmed\n草稿？\n- 1 b.md\n"
    )
    base = labels_digest(parse_labels(text))
    assert labels_digest(parse_labels(text.replace("# header", "# other").replace("标题", "别的"))) == base
    assert labels_digest(parse_labels(text.replace("草稿？", "改过的草稿？"))) == base
    assert labels_digest(parse_labels(text.replace("- 2 a.md", "- 1 a.md"))) != base
    assert labels_digest(parse_labels(text.replace("持久卷？", "持久卷是什么？"))) != base
    assert labels_digest(parse_labels(text.replace("[ ] confirmed", "[x] confirmed"))) != base


def test_split_file_is_made_once_and_tied_to_the_labels(tmp_path):
    questions = [question("q01"), question("q02")]
    path = tmp_path / "split.json"
    split = make_split(questions, seed=3, together=[["q01", "q02"]])
    save_split(path, split)
    with pytest.raises(FileExistsError):
        save_split(path, split)
    loaded = load_split(path)
    assert loaded == split
    check_split(loaded, questions)
    with pytest.raises(SplitError, match="frozen"):
        check_split(loaded, [question("q01", gains={"b.md": 2.0}), question("q02")])


def test_published_split_is_reproduced_from_its_seed():
    """The committed split must still come out of make_split, or its reports could not be rebuilt."""
    published = load_split(EVAL_SET / "split.json")
    questions = [q for q in load_labels(EVAL_SET / "questions.md") if q.qid in split_ids(published)]
    again = make_split(questions, published.seed, published.together)
    assert again.halves == published.halves and again.labels_digest == published.labels_digest


def test_extending_keeps_every_earlier_question_in_its_half():
    old = [question(f"t{i}", "term") for i in range(4)] + [question(f"h{i}", "howto") for i in range(2)]
    parent = make_split(old, seed=1)
    new = [question(f"t{i}", "term") for i in range(4, 8)] + [question(f"p{i}", "paraphrase") for i in range(4)]
    everything = old + new + [question("draft", "term", confirmed=False)]
    child = extend_split(parent, everything, seed=9, parent_file="split.json")
    for half in ("tuning", "heldout"):
        assert set(parent.halves[half]) <= set(child.halves[half])
        assert sum(q.startswith("t") for q in child.halves[half]) == 4  # balanced over old and new
        assert sum(q.startswith("p") for q in child.halves[half]) == 2
    assert split_ids(child) == {q.qid for q in everything if q.confirmed}
    assert child.extends == {"file": "split.json", "labels_digest": parent.labels_digest}
    assert child.labels_digest == labels_digest(everything)
    check_split(parent, everything)  # questions added later do not disturb the earlier split
    check_split(child, everything)


def test_extending_follows_and_guards_the_earlier_halves():
    old = [question(f"q0{i}", "term") for i in range(1, 5)]
    parent = make_split(old, seed=1)
    tuned, held = parent.halves["tuning"][0], parent.halves["heldout"][0]
    new = old + [question("q05", "paraphrase"), question("q06", "paraphrase")]
    child = extend_split(parent, new, seed=2, together=[[tuned, "q05"]])
    assert "q05" in child.halves["tuning"]  # a rewording joins the half of the question it rewords
    with pytest.raises(ValueError, match="different halves"):
        extend_split(parent, new, seed=2, together=[[tuned, held]])
    with pytest.raises(ValueError, match="beyond those already split"):
        extend_split(parent, old, seed=2)
    with pytest.raises(SplitError, match="frozen"):
        extend_split(parent, [question("q01", gains={"b.md": 2.0})] + new[1:], seed=2)


def test_a_batch_can_go_whole_into_one_half():
    old = [question(f"q0{i}", "term") for i in range(1, 5)]
    parent = make_split(old, seed=1)
    tuned = parent.halves["tuning"][0]
    new = old + [question("q05", "paraphrase"), question("q06", "paraphrase"), question("q07", "howto")]
    child = extend_split(parent, new, seed=2, together=[["q05", "q06"]], parent_file="split.json", into="heldout")
    assert child.halves["tuning"] == parent.halves["tuning"]
    assert child.halves["heldout"] == sorted(parent.halves["heldout"] + ["q05", "q06", "q07"])
    assert ["q05", "q06"] in child.together
    assert extend_split(parent, new, seed=99, into="heldout").halves == child.halves  # the seed is unused
    with pytest.raises(ValueError, match="another half"):
        extend_split(parent, new, seed=2, together=[[tuned, "q05"]], into="heldout")
    with pytest.raises(ValueError, match="no half"):
        extend_split(parent, new, seed=2, into="test")


def test_split_ids_sort_naturally(tmp_path):
    questions = [question(f"q{i:02d}") for i in range(95, 100)] + [question(f"q{i}") for i in range(100, 103)]
    split = make_split(questions, seed=4)
    for ids in split.halves.values():
        assert ids == sorted(ids, key=lambda qid: int(qid[1:]))
    path = tmp_path / "split-2.json"
    child = extend_split(make_split(questions[:4], seed=4), questions, seed=5, parent_file="split.json")
    save_split(path, child)
    assert load_split(path) == child


def test_rank_by_path_drops_misses_and_breaks_ties_by_path():
    matches = [match("b.md", fts=0.5), match("a.md", fts=0.5), match("c.md", fts=0.9), match("d.md", section=1.0)]
    assert rank_by_path(matches, "fts") == [("c.md", 0.9), ("a.md", 0.5), ("b.md", 0.5)]


def test_rrf_rewards_files_that_several_paths_agree_on():
    fused = rrf([[("a.md", 1.0), ("b.md", 0.5)], [("b.md", 1.0), ("c.md", 0.5)]])
    assert [path for path, _ in fused] == ["b.md", "a.md", "c.md"]
    assert fused[0][1] == pytest.approx(1 / (RRF_K + 2) + 1 / (RRF_K + 1))


def test_first_relevant_rank():
    ranking = [("x.md", 3.0), ("a.md", 2.0), ("b.md", 1.0)]
    assert first_relevant(ranking, {"b.md": 1.0, "a.md": 2.0}) == 2
    assert first_relevant(ranking, {"z.md": 2.0}) is None


def test_unit_share_values_always_include_the_configured_one():
    assert parse_unit_shares("0,1", 0.5) == [0.0, 0.5, 1.0]
    with pytest.raises(ValueError):
        parse_unit_shares("1.5", 0.5)


def test_evaluate_on_the_fixture_corpus(indexed):
    questions = [
        question("q1", text="持久卷的访问模式", gains={"concepts/storage/持久卷.md": 2.0}),
        question("q2", "identifier", text="maxSurge", gains={"concepts/workloads/deployment.md": 2.0}),
    ]
    config = replace(load_config(REPO_CONFIG), segmenter="bigram")
    runs = evaluate(indexed, questions, config, unit_shares=(0.0, 1.0))
    labels = [run.label for run in runs]
    assert labels[:2] == ["file_name", "file_path"]
    assert labels[2:4] == ["section u=0", "section u=1"]
    assert labels[-1] == "weights u=1"

    weights = next(r for r in runs if r.system == "weights" and r.unit_share == 0.0)
    assert weights.first_hit == {"q1": 1, "q2": 1}
    assert weights.mean()["ndcg@10"] == pytest.approx(1.0)
    name = next(r for r in runs if r.system == "file_name")
    assert name.first_hit["q2"] is None  # "maxSurge" is in no file name
    assert best_share(runs, "weights", 0.5, ["q1", "q2"]) == 0.0  # tied: neither is configured, lower wins


def test_wins_ties_losses_compare_question_by_question():
    from bodycraft.evaluate import SystemRun, wins_ties_losses

    a, b = SystemRun("a", None), SystemRun("b", None)
    for qid, x, y in (("q1", 1.0, 0.5), ("q2", 0.3, 0.3), ("q3", 0.0, 0.2), ("q4", 0.0, 0.1)):
        a.per_question[qid] = {"ndcg@10": x}
        b.per_question[qid] = {"ndcg@10": y}
    assert wins_ties_losses(a, b, ["q1", "q2", "q3", "q4"]) == (1, 1, 2)


def test_evaluate_compares_segmenters(indexed):
    pytest.importorskip("jieba")
    questions = [question("q1", text="怎么限制容器的内存", gains={"tasks/configure-memory-limits.md": 2.0})]
    config = load_config(REPO_CONFIG)
    runs = evaluate(indexed, questions, config, unit_shares=(0.5,), segmenters=["bigram", "jieba"])
    weights = [r for r in runs if r.system == "weights"]
    assert [r.segmenter for r in weights] == ["bigram", "jieba"]
    assert weights[1].label == "weights u=0.5 [jieba]"
    assert all(r.first_hit["q1"] == 1 for r in weights)


def test_segmenter_names_are_checked():
    from bodycraft.evaluate import parse_segmenters

    assert parse_segmenters("jieba", "bigram") == ["bigram", "jieba"]
    assert parse_segmenters(None, "bigram") == ["bigram"]
    with pytest.raises(ValueError):
        parse_segmenters("spaces", "bigram")


def test_sign_test_matches_the_published_values():
    assert sign_test_p(0, 0) == 1.0 and sign_test_p(3, 3) == 1.0
    assert sign_test_p(9, 3) == pytest.approx(0.146, abs=1e-3)  # README: 0.15
    assert sign_test_p(14, 9) == pytest.approx(0.405, abs=1e-3)  # README: 0.41
    assert sign_test_p(2, 10) == pytest.approx(0.0386, abs=1e-4)  # README: 0.04
    assert sign_test_p(5, 13) == sign_test_p(13, 5) == pytest.approx(0.0963, abs=1e-4)
    assert sign_test_p(0, 19) < 0.001


def test_fusion_subsets_and_their_names():
    assert len(ALL_FUSIONS) == 10  # 6 pairs and 4 triples; all four is plain rrf
    assert ("section", "fts") in ALL_FUSIONS and ("file_name", "file_path", "section", "fts") not in ALL_FUSIONS
    assert parse_fusions(["fts,section"]) == [("section", "fts")]  # put in path order
    assert parse_fusions(["all", "section,fts"]) == list(ALL_FUSIONS)
    for bad, message in ((["fts"], "at least two"), (["fts,vector"], "unknown path"), (["file_name,file_path,section,fts"], "plain rrf")):
        with pytest.raises(ValueError, match=message):
            parse_fusions(bad)


def test_fusion_over_a_subset_runs_alongside_the_systems(indexed):
    config = replace(load_config(REPO_CONFIG), segmenter="bigram")
    qs = [question("q1", gains={"concepts/storage/持久卷.md": 2.0}, text="持久卷的访问模式")]
    runs = evaluate(indexed, qs, config, unit_shares=(0.0, 0.5), fusions=[("section", "fts"), ("file_name", "file_path")])
    names = [(r.system, r.unit_share) for r in runs]
    assert ("rrf:section+fts", 0.0) in names and ("rrf:section+fts", 0.5) in names
    assert ("rrf:file_name+file_path", None) in names  # neither path depends on unit_share
    assert names.index(("rrf", 0.5)) < names.index(("rrf:file_name+file_path", None)) < names.index(("weights", 0.0))
    best = best_fusion(runs, ["q1"], "bigram")
    assert best is not None and best.system.startswith("rrf:")


def test_pairs_name_two_systems_that_the_run_has():
    assert parse_pairs(["vector:plain,vector", "rrf:section+fts@1, weights@0.5"]) == [
        (("vector:plain", None), ("vector", None)),
        (("rrf:section+fts", 1.0), ("weights", 0.5)),
    ]
    assert share_free("vector") and share_free("vector:plain") and share_free("rrf:file_name+vector")
    assert not share_free("weights+vector") and not share_free("rrf:section+vector")
    systems, shares = ("vector", "vector:plain", "weights", "rrf:section+fts"), (0.0, 0.5)
    check_pairs(parse_pairs(["vector:plain,vector", "rrf:section+fts@0,weights@0.5"]), systems, shares)
    for spec, message in (
        ("vector", "name two systems"),
        ("vector,weights@x", "not a unit_share"),
        ("vector,fts@0.5", "no system 'fts'"),
        ("vector@0.5,weights@0.5", "does not depend on unit_share"),
        ("vector,weights", "give weights a unit_share"),
        ("vector,weights@1", "give weights a unit_share"),
    ):
        with pytest.raises(ValueError, match=message):
            check_pairs(parse_pairs([spec]), systems, shares)


def test_ablation_names_parse_back_to_their_base():
    config = load_config(REPO_CONFIG)
    names = ablation_systems(config)
    assert names[:4] == ("weights-file_name", "weights-file_path", "weights-section", "weights-fts")
    assert names[4:] == ("weights-balanced", "weights-multi", "weights-precise", "weights-semantic")
    assert len(ablation_systems(config, vector=True)) == 8 + 9
    assert ablation_of("weights+vector-fts") == ("weights+vector", "fts")
    assert ablation_of("weights-precise") == ("weights", "precise")
    assert ablation_of("weights") is None and ablation_of("weights:searched") is None
    assert not share_free("weights-fts")
    clash = replace(config, profiles={**config.profiles, "fts": config.profiles["precise"]})
    with pytest.raises(ValueError, match="ambiguous"):
        ablation_systems(clash)


def test_switching_a_path_off_drops_the_files_only_it_found():
    from bodycraft.evaluate import _without

    found = [match("a.md", file_name=1.0, fts=0.5), match("b.md", file_name=0.8), match("c.md", vector=0.9)]
    kept = _without(found, "file_name", LITERAL_PATHS)
    assert [m.rel_path for m in kept] == ["a.md"]
    assert kept[0].rates["file_name"] == 0.0 and kept[0].rates["fts"] == 0.5
    assert [m.rel_path for m in _without(found, "file_name", VECTOR_PATHS)] == ["a.md", "c.md"]


def test_ablation_runs_at_the_configured_share_and_a_dominated_profile_changes_nothing(indexed):
    config = replace(load_config(REPO_CONFIG), segmenter="bigram")
    qs = [
        question("q1", text="持久卷的访问模式", gains={"concepts/storage/持久卷.md": 2.0}),
        question("q2", "identifier", text="maxSurge", gains={"concepts/workloads/deployment.md": 2.0}),
    ]
    runs = evaluate(indexed, qs, config, unit_shares=(0.0, 0.5), ablate=True)
    ablated = [r for r in runs if ablation_of(r.system)]
    assert [r.system for r in ablated] == sorted(ablation_systems(config))
    assert {r.unit_share for r in ablated} == {0.5}
    names = [r.system for r in runs]
    assert names.index("weights") < names.index("weights-fts") and names[-1] == "weights-semantic"
    whole = next(r for r in runs if r.system == "weights" and r.unit_share == 0.5)
    # with the vector path off, precise gives every literal path at least the weight that semantic and multi give
    for name in ("weights-semantic", "weights-multi"):
        assert next(r for r in ablated if r.system == name).per_question == whole.per_question
    assert next(r for r in ablated if r.system == "weights-section").first_hit["q1"] is not None
    with pytest.raises(ValueError, match="configured unit_share"):
        evaluate(indexed, qs, config, unit_shares=(0.0,), ablate=True)
