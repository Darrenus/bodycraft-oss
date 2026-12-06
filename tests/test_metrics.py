import math

from bodycraft.metrics import dcg, evaluate_all, hit_at_k, mean_metrics, mrr, ndcg, precision_at_k


def test_perfect_ranking_scores_one():
    ranking = ["a", "b", "c", "d"]
    assert ndcg(ranking, {"a", "b"}, k=4) == 1.0
    assert mrr(ranking, {"a", "b"}) == 1.0


def test_ndcg_rewards_earlier_positions():
    relevant = {"c"}
    early = ndcg(["c", "a", "b"], relevant, k=3)
    late = ndcg(["a", "b", "c"], relevant, k=3)
    assert early > late
    assert early == 1.0


def test_ndcg_is_zero_when_nothing_relevant():
    assert ndcg(["a", "b"], set()) == 0.0
    assert ndcg(["a", "b"], {"z"}, k=2) == 0.0


def test_dcg_discount_matches_definition():
    # Two relevant items at positions 1 and 3.
    got = dcg(["a", "x", "b"], {"a", "b"})
    want = 1 / math.log2(2) + 1 / math.log2(4)
    assert math.isclose(got, want)


def test_graded_relevance_outranks_binary():
    graded = {"a": 3.0, "b": 1.0}
    good = ndcg(["a", "b"], graded, k=2)
    bad = ndcg(["b", "a"], graded, k=2)
    assert good == 1.0
    assert bad < good


def test_mrr_uses_first_hit_only():
    assert mrr(["x", "y", "a"], {"a", "y"}) == 0.5


def test_mrr_is_zero_without_a_hit():
    assert mrr(["x", "y"], {"a"}) == 0.0


def test_hit_at_k_is_binary():
    assert hit_at_k(["x", "a", "y"], {"a"}, k=2) == 1.0
    assert hit_at_k(["x", "a", "y"], {"a"}, k=1) == 0.0
    assert hit_at_k(["a", "b"], {"a", "b"}, k=5) == 1.0  # two hits still count once
    assert hit_at_k([], {"a"}, k=5) == 0.0
    assert hit_at_k(["a"], {"a"}, k=0) == 0.0


def test_precision_at_k_divides_by_k_not_by_results_returned():
    assert precision_at_k(["a", "x", "b", "y"], {"a", "b"}, k=4) == 0.5
    # One relevant result out of a possible five is 0.2. Dividing by the number of
    # results returned would report a perfect 1.0 for a search that found almost nothing.
    assert precision_at_k(["a"], {"a"}, k=5) == 0.2
    assert precision_at_k([], {"a"}, k=5) == 0.0
    assert precision_at_k(["a"], {"a"}, k=0) == 0.0


def test_evaluate_all_reports_every_metric():
    got = evaluate_all(["a", "x"], {"a"}, k=2)
    assert set(got) == {"ndcg@2", "mrr", "hit@2", "precision@2"}
    assert got["mrr"] == 1.0
    assert got["precision@2"] == 0.5


def test_a_degenerate_config_cannot_hide_behind_one_metric():
    # A ranking that buries the only relevant file scores badly on all three,
    # which is the property the tuner relies on.
    got = evaluate_all(["x", "y", "z", "a"], {"a"}, k=3)
    assert got["ndcg@3"] == 0.0
    assert got["hit@3"] == 0.0
    assert got["precision@3"] == 0.0
    assert got["mrr"] == 0.25


def test_mean_metrics_macro_averages_and_tolerates_missing_keys():
    got = mean_metrics([{"ndcg": 1.0, "mrr": 1.0}, {"ndcg": 0.0}])
    assert got["ndcg"] == 0.5
    assert got["mrr"] == 0.5


def test_mean_metrics_of_nothing_is_empty():
    assert mean_metrics([]) == {}
