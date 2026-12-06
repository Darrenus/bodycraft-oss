import pytest

from bodycraft.config import DIMENSIONS, parse_config
from bodycraft.retrieve import FileMatch
from bodycraft.score import score_files


def profile(**weights):
    return {"scores": {dim: weights.get(dim, 0.0) for dim in DIMENSIONS}}


CONFIG = parse_config(
    {
        "profiles": {
            "names": profile(file_name=4.0, fts=2.0),
            "text": profile(fts=6.0),
        }
    }
)


def match(path, file_id=1, **rates):
    full = {dim: rates.get(dim, 0.0) for dim in DIMENSIONS}
    return FileMatch(file_id, path, full, {})


def test_each_file_takes_its_best_profile():
    ranked = score_files([match("a.md", file_name=1.0), match("b.md", 2, fts=0.5)], CONFIG)
    a, b = ranked
    assert (a.rel_path, a.winner, a.score) == ("a.md", "names", 4.0)
    assert (b.rel_path, b.winner, b.score) == ("b.md", "text", 3.0)
    assert b.profile_scores == {"names": 1.0, "text": 3.0}


def test_contributions_explain_the_score():
    (f,) = score_files([match("a.md", file_name=0.5, fts=0.8)], CONFIG)
    assert sum(f.contributions.values()) == pytest.approx(f.score)
    assert f.contributions["fts"] == pytest.approx(CONFIG.profiles[f.winner]["fts"] * 0.8)


def test_ties_are_broken_by_path():
    ranked = score_files([match("b.md", 1, fts=0.5), match("a.md", 2, fts=0.5)], CONFIG)
    assert [f.rel_path for f in ranked] == ["a.md", "b.md"]


def test_changing_a_weight_changes_the_ranking():
    files = [match("name-hit.md", 1, file_name=1.0), match("text-hit.md", 2, fts=1.0)]
    assert score_files(files, CONFIG)[0].rel_path == "text-hit.md"  # 6.0 beats 4.0
    boosted = parse_config({"profiles": {"names": profile(file_name=9.0), "text": profile(fts=6.0)}})
    assert score_files(files, boosted)[0].rel_path == "name-hit.md"
