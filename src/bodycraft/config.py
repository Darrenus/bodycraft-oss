"""Weight configuration: load, validate, fingerprint and hot-reload.

The scoring weights live in ``config/strategy_weights.json`` so that tuning writes
data, never code. This module is the only reader of that file.

- ``load_config`` parses and validates it, and fails loudly on a typo: a missing or
  misspelled dimension, a negative weight, a string where a number belongs.
- Auxiliary parameters (``params``) are named in ``PARAMS`` with their allowed range
  and default. An unknown name or a value out of range is an error; a parameter the
  file leaves out takes its default, and the default is part of the config, so the
  digest always describes what was actually used.
- ``segmenter`` chooses how the query analysis splits Chinese (``query.py``): the
  dictionary-free ``"bigram"`` default, or ``"jieba"`` dictionary words.
- ``vector`` turns the vector path on (``vector.py``); it is off by default, and needs
  vectors made by ``bodycraft embed``. ``vector_query`` says how a question is embedded:
  with the model's retrieval instruction in front (``"instruction"``, the default) or as
  it is (``"plain"``).
- ``graph`` turns the graph path on (``graph.py``); it is off by default, and needs the
  entity graph made by ``bodycraft graph``.
- ``WeightConfig.digest`` is a short fingerprint of the weights alone. It goes into
  ``search_log.config_digest``, so every logged ranking can be traced back to the
  exact weights that produced it. Key order, whitespace and ``_note`` fields do not
  change it; changing any weight does. A setting added after results were first
  published (today: ``segmenter``) enters the fingerprint only when it differs from its
  default, so a configuration that does not use it keeps the fingerprint already
  recorded in those results. The same goes for ``vector``: a configuration with the
  vector path off has the fingerprint it had before the path existed, and
  ``vector_query`` enters the fingerprint only when the path is on, the only time it
  changes a ranking. Likewise ``graph`` enters it only when it is on.
- ``ConfigStore`` re-reads the file when it changes on disk, so a search always uses
  the current weights without a restart. If an edit leaves the file invalid, the
  store keeps serving the last good config and records the error instead of
  failing every search mid-edit.
"""

from __future__ import annotations

import hashlib
import json
import math
import os
from dataclasses import dataclass, field
from pathlib import Path
from typing import Any, Dict, Mapping, Optional, Tuple

from .query import SEGMENTERS

DEFAULT_SEGMENTER = "bigram"
VECTOR_QUERIES = ("instruction", "plain")
DEFAULT_VECTOR_QUERY = "instruction"

# The six per-file match dimensions. File name and path are one retrieval path but
# are scored separately, because a hit in the name is far stronger evidence.
DIMENSIONS = ("file_name", "file_path", "section", "fts", "vector", "graph")

# Auxiliary scoring parameters: name -> (lowest, highest, default).
PARAMS: Dict[str, Tuple[float, float, float]] = {
    # How the section and full-text paths add up a file. 0 counts every term found
    # anywhere in the file; 1 counts only the terms of its best single title or chunk.
    # The default is the midpoint; a sweep on the tuning half of eval/k8s-zh kept it.
    "unit_share": (0.0, 1.0, 0.5),
}


@dataclass(frozen=True)
class WeightConfig:
    """Validated weights: ``profiles[name][dimension] -> weight``, plus named params."""

    profiles: Mapping[str, Mapping[str, float]]
    params: Mapping[str, float] = field(default_factory=dict)
    segmenter: str = DEFAULT_SEGMENTER
    vector: bool = False
    vector_query: str = DEFAULT_VECTOR_QUERY
    graph: bool = False

    @property
    def digest(self) -> str:
        """16-hex-character fingerprint of the weights, independent of formatting."""
        fingerprinted: Dict[str, Any] = {"profiles": self.profiles, "params": self.params}
        if self.segmenter != DEFAULT_SEGMENTER:
            fingerprinted["segmenter"] = self.segmenter
        if self.vector:
            fingerprinted["vector"] = {"query": self.vector_query}
        if self.graph:
            fingerprinted["graph"] = True
        canonical = json.dumps(fingerprinted, sort_keys=True, separators=(",", ":"))
        return hashlib.sha256(canonical.encode("utf-8")).hexdigest()[:16]


def _number(value: Any, where: str) -> float:
    # bool is a subclass of int in Python; a weight of `true` is a typo, not 1.0.
    if isinstance(value, bool) or not isinstance(value, (int, float)):
        raise ValueError(f"{where}: expected a number, got {value!r}")
    number = float(value)
    if not math.isfinite(number):
        raise ValueError(f"{where}: expected a finite number, got {value!r}")
    return number


def parse_config(raw: Any) -> WeightConfig:
    """Validate a decoded JSON document and return the weights it describes."""
    if not isinstance(raw, dict):
        raise ValueError("config: top level must be a JSON object")
    known = ("profiles", "params", "segmenter", "vector", "vector_query", "graph")
    unknown = [key for key in raw if key not in known and not key.startswith("_")]
    if unknown:
        raise ValueError(f"config: unknown top-level keys {unknown} (notes must start with '_')")

    profiles_raw = raw.get("profiles")
    if not isinstance(profiles_raw, dict) or not profiles_raw:
        raise ValueError("config: 'profiles' must be a non-empty object")

    profiles: Dict[str, Dict[str, float]] = {}
    for name, profile in profiles_raw.items():
        scores = profile.get("scores") if isinstance(profile, dict) else None
        if not isinstance(scores, dict):
            raise ValueError(f"profiles.{name}: expected an object with a 'scores' object")
        missing = [dim for dim in DIMENSIONS if dim not in scores]
        extra = [dim for dim in scores if dim not in DIMENSIONS]
        if missing or extra:
            raise ValueError(f"profiles.{name}.scores: missing {missing}, unknown {extra}")
        weights = {}
        for dim in DIMENSIONS:
            weight = _number(scores[dim], f"profiles.{name}.scores.{dim}")
            if weight < 0:
                raise ValueError(f"profiles.{name}.scores.{dim}: weights cannot be negative")
            weights[dim] = weight
        profiles[name] = weights

    params_raw = raw.get("params", {})
    if not isinstance(params_raw, dict):
        raise ValueError("config: 'params' must be an object")
    unknown_params = [key for key in params_raw if key not in PARAMS]
    if unknown_params:
        raise ValueError(f"params: unknown {unknown_params}; known: {sorted(PARAMS)}")
    params = {key: default for key, (_, _, default) in PARAMS.items()}
    for key, value in params_raw.items():
        number = _number(value, f"params.{key}")
        low, high, _ = PARAMS[key]
        if not low <= number <= high:
            raise ValueError(f"params.{key}: {number} is outside [{low}, {high}]")
        params[key] = number

    segmenter = raw.get("segmenter", DEFAULT_SEGMENTER)
    if segmenter not in SEGMENTERS:
        raise ValueError(f"segmenter: {segmenter!r} is not one of {SEGMENTERS}")

    vector = raw.get("vector", False)
    if not isinstance(vector, bool):
        raise ValueError(f"vector: expected true or false, got {vector!r}")
    vector_query = raw.get("vector_query", DEFAULT_VECTOR_QUERY)
    if vector_query not in VECTOR_QUERIES:
        raise ValueError(f"vector_query: {vector_query!r} is not one of {VECTOR_QUERIES}")
    graph = raw.get("graph", False)
    if not isinstance(graph, bool):
        raise ValueError(f"graph: expected true or false, got {graph!r}")

    return WeightConfig(
        profiles=profiles,
        params=params,
        segmenter=segmenter,
        vector=vector,
        vector_query=vector_query,
        graph=graph,
    )


def load_config(path: str | Path) -> WeightConfig:
    """Read and validate a weight configuration file."""
    with open(path, encoding="utf-8") as handle:
        return parse_config(json.load(handle))


class ConfigStore:
    """Serves the current weights, re-reading the file whenever it changes on disk.

    A change is detected by the file's modification time and size, checked on every
    ``get()``. The first load must succeed; later invalid edits are recorded in
    ``last_error`` and the previous config stays in service until the file is fixed.
    """

    def __init__(self, path: str | Path) -> None:
        self.path = Path(path)
        self.last_error: Optional[Exception] = None
        self._stamp = self._read_stamp()
        self._config = load_config(self.path)

    def _read_stamp(self) -> Tuple[int, int]:
        stat = os.stat(self.path)
        return (stat.st_mtime_ns, stat.st_size)

    def get(self) -> WeightConfig:
        try:
            stamp = self._read_stamp()
        except OSError as error:  # file briefly missing during an editor's save
            self.last_error = error
            return self._config
        if stamp != self._stamp:
            try:
                self._config = load_config(self.path)
                self.last_error = None
            except (OSError, ValueError) as error:  # json.JSONDecodeError is a ValueError
                self.last_error = error
            self._stamp = stamp
        return self._config
