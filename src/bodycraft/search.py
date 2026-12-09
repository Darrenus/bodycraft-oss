"""One search, end to end: analyse, retrieve, score, log.

``search`` is the pure pipeline. ``Searcher`` holds an open index and a ``ConfigStore``
and asks the store for the weights on every call, so editing
``strategy_weights.json`` changes the next search without a restart.

Every search is logged, unless asked not to, with the fingerprint of the weights that
produced it and the per-path match rates of its top candidates. The log holds
features only, never text. Because the rates are kept, a logged search can be
re-scored under different profile weights without running retrieval again, which is
what makes a weight search over many queries cheap. Changing a ``params`` value
changes the rates themselves, so that needs retrieval to run again.

The vector path runs when the weights file turns it on (``"vector": true``). The
``Searcher`` then loads the index's vectors and their embedder the first time they are
needed, and keeps them; an index without current vectors is an error, not a silent
fallback to the literal paths. The graph path is the same: ``"graph": true`` turns it
on, and the ``Searcher`` loads the index's entity graph (``bodycraft graph``) once.
"""

from __future__ import annotations

import json
import sqlite3
from dataclasses import dataclass
from datetime import datetime, timezone
from pathlib import Path
from typing import Dict, List, Optional

from .config import ConfigStore, WeightConfig
from .query import analyze_query
from .retrieve import retrieve
from .schema import connect
from .score import ScoredFile, score_files

# How many candidates a log row keeps. More than are shown, so that re-scoring under
# other weights can promote a file from below the visible cut.
LOG_CANDIDATES = 50


@dataclass
class SearchResult:
    query: str
    term_weights: Dict[str, float]
    results: List[ScoredFile]  # every retrieved file, best first
    config_digest: str
    search_id: Optional[int] = None  # row in search_log, if logged
    vector: bool = False  # whether the vector path ran
    graph: bool = False  # whether the graph path ran

    def top(self, n: int) -> List[ScoredFile]:
        return self.results[:n]


def _log_row(file: ScoredFile) -> dict:
    return {
        "file_id": file.file_id,
        "path": file.rel_path,
        "score": round(file.score, 6),
        "winner": file.winner,
        "match_rates": {dim: round(rate, 6) for dim, rate in file.rates.items() if rate > 0},
        "hit_paths": file.hit_paths,
    }


def search(
    conn: sqlite3.Connection,
    query: str,
    config: WeightConfig,
    *,
    log: bool = True,
    vectors=None,
    graph=None,
) -> SearchResult:
    """``vectors`` is a ``vector.VectorSearch``, needed when the config turns the vector path on;
    ``graph`` is a ``graph.GraphIndex``, needed when it turns the graph path on."""
    vector_rates = None
    if config.vector:
        if vectors is None:
            raise ValueError("the weights file turns the vector path on, but no vectors were given")
        vector_rates = vectors.rates(query, config.vector_query)
    graph_rates = None
    if config.graph:
        if graph is None:
            raise ValueError("the weights file turns the graph path on, but no entity graph was given")
        graph_rates = graph.rates(query)
    analyzed = analyze_query(query, segmenter=config.segmenter)
    weights, matches = retrieve(
        conn,
        analyzed.terms,
        analyzed.pieces,
        unit_share=config.params["unit_share"],
        vector_rates=vector_rates,
        graph_rates=graph_rates,
    )
    ranked = score_files(matches, config)
    result = SearchResult(query, weights, ranked, config.digest, vector=config.vector, graph=config.graph)
    if log:
        with conn:
            result.search_id = conn.execute(
                "INSERT INTO search_log (query, created_at, config_digest, results_json) VALUES (?, ?, ?, ?)",
                (
                    query,
                    datetime.now(timezone.utc).isoformat(timespec="seconds"),
                    config.digest,
                    json.dumps([_log_row(f) for f in ranked[:LOG_CANDIDATES]], ensure_ascii=False),
                ),
            ).lastrowid
    return result


class Searcher:
    """An open index plus hot-reloaded weights."""

    def __init__(self, db_path: str | Path, config_path: str | Path) -> None:
        self.conn = connect(db_path)
        self.config_store = ConfigStore(config_path)
        self._vectors = None
        self._graph = None

    def search(self, query: str, *, log: bool = True) -> SearchResult:
        config = self.config_store.get()
        if config.vector and self._vectors is None:
            from .vector import VectorSearch  # numpy and the model only when asked for

            self._vectors = VectorSearch.load(self.conn)
        if config.graph and self._graph is None:
            from .graph import GraphIndex

            self._graph = GraphIndex.load(self.conn)
        return search(self.conn, query, config, log=log, vectors=self._vectors, graph=self._graph)

    def close(self) -> None:
        self.conn.close()

    def __enter__(self) -> "Searcher":
        return self

    def __exit__(self, *exc) -> None:
        self.close()
