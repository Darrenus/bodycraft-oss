import json
import os
import shutil

import pytest

from bodycraft.config import load_config
from bodycraft.search import Searcher, search

from conftest import REPO_CONFIG


@pytest.fixture()
def config():
    return load_config(REPO_CONFIG)


@pytest.mark.parametrize(
    "query, expected_top",
    [
        ("如何设置内存限制", "tasks/configure-memory-limits.md"),
        ("持久卷的访问模式", "concepts/storage/持久卷.md"),
        ("Deployment 滚动更新", "concepts/workloads/deployment.md"),
        ("为什么 Pod 一直 Pending", "faq.md"),
        ("CPU 限流", "tasks/configure-cpu-limits.md"),
        ("OOMKilled", "tasks/configure-memory-limits.md"),
    ],
)
def test_the_expected_file_ranks_first(indexed, config, query, expected_top):
    result = search(indexed, query, config, log=False)
    assert result.results[0].rel_path == expected_top


def test_a_search_is_logged_as_features_only(indexed, config):
    result = search(indexed, "内存限制 OOMKilled", config)
    row = indexed.execute("SELECT * FROM search_log WHERE search_id = ?", (result.search_id,)).fetchone()
    assert row["query"] == "内存限制 OOMKilled"
    assert row["config_digest"] == config.digest
    assert row["label_source"] is None  # never inferred
    logged = json.loads(row["results_json"])
    assert logged[0]["path"] == result.results[0].rel_path
    assert set(logged[0]) == {"file_id", "path", "score", "winner", "match_rates", "hit_paths"}
    assert "终止" not in row["results_json"]  # no chunk text in the log


def test_logged_rates_are_enough_to_rescore_without_retrieval(indexed, config):
    result = search(indexed, "Deployment 滚动更新", config)
    logged = json.loads(
        indexed.execute("SELECT results_json FROM search_log WHERE search_id = ?", (result.search_id,)).fetchone()[0]
    )
    for entry, scored in zip(logged, result.results):
        rescored = max(
            sum(weights[dim] * entry["match_rates"].get(dim, 0.0) for dim in weights)
            for weights in config.profiles.values()
        )
        assert rescored == pytest.approx(scored.score, abs=1e-5)


def test_no_log_writes_nothing(indexed, config):
    result = search(indexed, "Pod", config, log=False)
    assert result.search_id is None
    assert indexed.execute("SELECT COUNT(*) FROM search_log").fetchone()[0] == 0


def test_a_query_with_no_terms_returns_nothing(indexed, config):
    result = search(indexed, "如何？", config, log=False)
    assert result.results == [] and result.term_weights == {}


def test_searcher_picks_up_a_weight_edit_without_restarting(tmp_path, indexed):
    db = tmp_path / "index.db"  # the `indexed` fixture built it here
    weights_file = tmp_path / "weights.json"
    shutil.copy(REPO_CONFIG, weights_file)
    with Searcher(db, weights_file) as searcher:
        first = searcher.search("storage", log=False)
        assert first.results[0].winner == "balanced"  # the only profile with path weight 1.0

        raw = json.loads(weights_file.read_text(encoding="utf-8"))
        raw["profiles"]["precise"]["scores"]["file_path"] = 5.0
        weights_file.write_text(json.dumps(raw), encoding="utf-8")
        stat = weights_file.stat()
        os.utime(weights_file, ns=(stat.st_atime_ns, stat.st_mtime_ns + 1_000_000))

        second = searcher.search("storage", log=False)
        assert second.config_digest != first.config_digest
        assert second.results[0].winner == "precise"
        assert second.results[0].score == pytest.approx(5.0)
