import math
import os
import subprocess
import sys
from pathlib import Path

import pytest

from bodycraft.retrieve import idf, retrieve, term_weights

SRC = str(Path(__file__).resolve().parents[1] / "src")


def by_path(matches):
    return {m.rel_path: m for m in matches}


def test_each_path_reports_its_own_rate(indexed):
    weights, matches = retrieve(indexed, ["内存限制"])
    memory = by_path(matches)["tasks/configure-memory-limits.md"]
    assert memory.rates["section"] == 1.0  # in the title and a heading
    assert memory.rates["fts"] == 1.0  # in the body
    assert memory.rates["file_name"] == 0.0  # the file name is English
    assert memory.hit_paths == ["section", "fts"]


def test_file_name_and_directory_are_separate_dimensions(indexed):
    _, matches = retrieve(indexed, ["持久卷"])
    volume = by_path(matches)["concepts/storage/持久卷.md"]
    assert volume.rates["file_name"] == 1.0 and volume.rates["file_path"] == 0.0

    _, matches = retrieve(indexed, ["storage"])
    assert list(by_path(matches)) == ["concepts/storage/持久卷.md"]
    volume = matches[0]
    assert volume.rates["file_path"] == 1.0 and volume.rates["file_name"] == 0.0


def test_name_and_path_matching_ignore_case(indexed):
    _, matches = retrieve(indexed, ["MEMORY", "Storage"])
    assert set(by_path(matches)) == {"tasks/configure-memory-limits.md", "concepts/storage/持久卷.md"}


def test_rates_are_the_weighted_share_of_terms_found(indexed):
    weights, matches = retrieve(indexed, ["OOMKilled", "Pod"])
    assert weights["OOMKilled"] > weights["Pod"]  # rarer term, larger weight
    total = weights["OOMKilled"] + weights["Pod"]
    rates = by_path(matches)
    assert rates["tasks/configure-memory-limits.md"].rates["fts"] == pytest.approx(weights["OOMKilled"] / total)
    assert rates["faq.md"].rates["fts"] == pytest.approx(weights["Pod"] / total)


def test_terms_found_nowhere_get_no_weight_and_do_not_dilute(indexed):
    weights, matches = retrieve(indexed, ["OOMKilled", "不存在的词"])
    assert weights["不存在的词"] == 0.0
    assert by_path(matches)["tasks/configure-memory-limits.md"].rates["fts"] == 1.0


def test_unbuilt_paths_are_reported_as_zero(indexed):
    _, matches = retrieve(indexed, ["Pod"])
    assert all(m.rates["vector"] == 0.0 and m.rates["graph"] == 0.0 for m in matches)


def test_no_terms_or_no_hits_return_nothing(indexed):
    assert retrieve(indexed, []) == ({}, [])
    assert retrieve(indexed, ["  "]) == ({}, [])
    weights, matches = retrieve(indexed, ["不存在的词"])
    assert matches == [] and weights == {"不存在的词": 0.0}


def test_idf_is_positive_and_falls_with_frequency():
    assert idf(100, 1) > idf(100, 10) > idf(100, 100) > 0


def test_pieces_of_one_phrase_share_one_weight(indexed):
    # 置内 straddles two words, so it is rarer than 内存; by rarity alone it would
    # outweigh the real word. Within a phrase every piece gets the group average.
    terms = ["设置内存限制", "设置", "置内", "内存", "存限", "限制"]
    pieces = {"设置内存限制": terms[1:]}
    plain, _ = retrieve(indexed, terms)
    grouped, _ = retrieve(indexed, terms, pieces)
    assert plain["置内"] > plain["内存"]
    found = [p for p in terms[1:] if grouped[p] > 0]
    assert len({round(grouped[p], 9) for p in found}) == 1
    assert grouped["设置内存限制"] == plain["设置内存限制"]  # the phrase keeps its own weight


def test_term_weights_ignore_pieces_that_were_not_found():
    weights = term_weights(["词组", "甲乙", "乙丙"], {"词组": 1, "甲乙": 9, "乙丙": 0}, 10, {"词组": ["甲乙", "乙丙"]})
    assert weights["乙丙"] == 0.0
    assert weights["甲乙"] == pytest.approx(idf(10, 9))


def test_unit_share_trades_whole_file_coverage_for_terms_found_together(indexed):
    # In the memory doc, 128Mi sits in a code block and OOMKilled in a later section:
    # both are in the file, never in the same chunk.
    def fts_rate(share):
        _, matches = retrieve(indexed, ["128Mi", "OOMKilled"], unit_share=share)
        return by_path(matches)["tasks/configure-memory-limits.md"].rates["fts"]

    assert fts_rate(0.0) == pytest.approx(1.0)  # whole file: both terms present
    assert fts_rate(1.0) == pytest.approx(0.5)  # best chunk holds one of the two
    assert fts_rate(0.5) == pytest.approx(0.75)


def test_name_and_path_rates_do_not_depend_on_unit_share(indexed):
    rates = [by_path(retrieve(indexed, ["storage"], unit_share=s)[1])["concepts/storage/持久卷.md"].rates for s in (0.0, 1.0)]
    assert rates[0]["file_path"] == rates[1]["file_path"] == 1.0


def test_best_unit_rate_does_not_depend_on_string_hashing():
    # A set yields its terms in an order that changes with PYTHONHASHSEED, and float
    # addition depends on order: (0.1 + 0.2) + 0.3 != (0.3 + 0.2) + 0.1. Summed in set
    # order, files that should tie came out a last bit apart, and the tie was decided by
    # that bit instead of by path; a held-out question moved from 7th to 11th.
    code = (
        "from bodycraft.retrieve import _best_unit\n"
        "w = {'alpha': 0.1, 'beta': 0.2, 'gamma': 0.3}\n"
        "print(repr(_best_unit({t: [(1, 7)] for t in w}, w, 1.0)[7]))\n"
    )
    seen = set()
    for seed in range(16):
        env = dict(os.environ, PYTHONHASHSEED=str(seed), PYTHONPATH=SRC)
        done = subprocess.run([sys.executable, "-c", code], env=env, capture_output=True, text=True, check=True)
        seen.add(done.stdout.strip())
    assert seen == {repr(math.fsum([0.1, 0.2, 0.3]))}
