import json
import os
from pathlib import Path

import pytest

from bodycraft.config import DIMENSIONS, PARAMS, ConfigStore, load_config, parse_config

SHIPPED = Path(__file__).resolve().parent.parent / "config" / "strategy_weights.json"


def _profile(**overrides):
    scores = {dim: 1.0 for dim in DIMENSIONS}
    scores.update(overrides)
    return {"scores": scores}


def _write(path, document, mtime_ns):
    path.write_text(json.dumps(document), encoding="utf-8")
    # Set the modification time explicitly: two writes inside one clock tick
    # must still look like a change.
    os.utime(path, ns=(mtime_ns, mtime_ns))


def test_shipped_config_is_valid():
    config = load_config(SHIPPED)
    assert set(config.profiles) == {"precise", "semantic", "multi", "balanced"}
    for weights in config.profiles.values():
        assert set(weights) == set(DIMENSIONS)


def test_a_missing_dimension_is_rejected():
    scores = {dim: 1.0 for dim in DIMENSIONS if dim != "graph"}
    with pytest.raises(ValueError, match="missing"):
        parse_config({"profiles": {"p": {"scores": scores}}})


def test_a_misspelled_dimension_is_rejected():
    profile = _profile()
    profile["scores"]["vectro"] = profile["scores"].pop("vector")
    with pytest.raises(ValueError, match="unknown"):
        parse_config({"profiles": {"p": profile}})


@pytest.mark.parametrize("bad", [-1, "1.0", True, None, float("nan")])
def test_a_bad_weight_is_rejected(bad):
    with pytest.raises(ValueError):
        parse_config({"profiles": {"p": _profile(fts=bad)}})


def test_an_unknown_top_level_key_is_rejected_but_notes_are_allowed():
    with pytest.raises(ValueError, match="unknown top-level"):
        parse_config({"profiles": {"p": _profile()}, "profile": {}})
    parse_config({"profiles": {"p": _profile()}, "_note": "free text"})


def test_digest_ignores_key_order_and_notes():
    a = parse_config({"profiles": {"p": _profile(), "q": _profile(vector=2.0)}})
    b = parse_config({"_note": "x", "profiles": {"q": _profile(vector=2.0), "p": _profile()}})
    assert a.digest == b.digest
    assert len(a.digest) == 16


def test_digest_changes_when_a_weight_changes():
    a = parse_config({"profiles": {"p": _profile()}})
    b = parse_config({"profiles": {"p": _profile(fts=1.01)}})
    assert a.digest != b.digest


def test_store_reloads_after_the_file_changes(tmp_path):
    path = tmp_path / "weights.json"
    _write(path, {"profiles": {"p": _profile(vector=1.0)}}, 1_000_000_000)
    store = ConfigStore(path)
    assert store.get().profiles["p"]["vector"] == 1.0

    _write(path, {"profiles": {"p": _profile(vector=3.0)}}, 2_000_000_000)
    assert store.get().profiles["p"]["vector"] == 3.0  # no restart, no explicit reload


def test_store_keeps_the_last_good_config_while_an_edit_is_invalid(tmp_path):
    path = tmp_path / "weights.json"
    _write(path, {"profiles": {"p": _profile(vector=1.0)}}, 1_000_000_000)
    store = ConfigStore(path)

    path.write_text('{"profiles": {"p": ', encoding="utf-8")  # half-saved file
    os.utime(path, ns=(2_000_000_000, 2_000_000_000))
    assert store.get().profiles["p"]["vector"] == 1.0
    assert store.last_error is not None

    _write(path, {"profiles": {"p": _profile(vector=2.0)}}, 3_000_000_000)
    assert store.get().profiles["p"]["vector"] == 2.0
    assert store.last_error is None


def test_the_first_load_must_succeed(tmp_path):
    path = tmp_path / "weights.json"
    path.write_text("not json", encoding="utf-8")
    with pytest.raises(ValueError):
        ConfigStore(path)


# --- auxiliary params ------------------------------------------------------------


def _with_params(params):
    raw = json.loads(SHIPPED.read_text(encoding="utf-8"))
    raw["params"] = params
    return raw


def test_a_param_the_file_leaves_out_takes_its_default():
    config = parse_config(_with_params({}))
    assert config.params == {name: default for name, (_, _, default) in PARAMS.items()}


def test_the_digest_covers_defaulted_params():
    # Writing a param out at its default must not change what the digest says.
    default = PARAMS["unit_share"][2]
    assert parse_config(_with_params({})).digest == parse_config(_with_params({"unit_share": default})).digest
    assert parse_config(_with_params({"unit_share": 0.9})).digest != parse_config(_with_params({})).digest


def test_unknown_params_are_rejected():
    with pytest.raises(ValueError, match="unknown"):
        parse_config(_with_params({"unit_shar": 0.5}))


@pytest.mark.parametrize("value", [-0.1, 1.5])
def test_params_out_of_range_are_rejected(value):
    with pytest.raises(ValueError, match="outside"):
        parse_config(_with_params({"unit_share": value}))


def test_segmenter_defaults_to_bigram_and_keeps_old_fingerprints():
    import copy
    import json

    import pytest

    from bodycraft.config import parse_config

    from conftest import REPO_CONFIG

    raw = json.loads(REPO_CONFIG.read_text(encoding="utf-8"))
    raw.pop("segmenter", None)
    base = parse_config(raw)
    assert base.segmenter == "bigram"
    # The fingerprint recorded in eval/k8s-zh/results/ before segmenter existed.
    assert base.digest == "7060ff9830225f12"
    explicit = copy.deepcopy(raw)
    explicit["segmenter"] = "bigram"
    assert parse_config(explicit).digest == base.digest  # results already published keep their fingerprint
    explicit["segmenter"] = "jieba"
    assert parse_config(explicit).digest != base.digest
    explicit["segmenter"] = "spaces"
    with pytest.raises(ValueError, match="segmenter"):
        parse_config(explicit)


def test_the_vector_path_is_off_by_default_and_leaves_the_fingerprint_alone():
    shipped = load_config(SHIPPED)
    raw = json.loads(SHIPPED.read_text(encoding="utf-8"))
    assert not shipped.vector and shipped.vector_query == "instruction"
    off = parse_config({**raw, "vector": False, "vector_query": "plain"})
    assert off.digest == shipped.digest  # the question form changes nothing while the path is off
    on = parse_config({**raw, "vector": True})
    on_plain = parse_config({**raw, "vector": True, "vector_query": "plain"})
    assert on.vector and len({shipped.digest, on.digest, on_plain.digest}) == 3
    for bad in ({"vector": 1}, {"vector": "yes"}, {"vector_query": "both"}):
        with pytest.raises(ValueError):
            parse_config({**raw, **bad})
