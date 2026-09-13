"""Ranking metrics for retrieval evaluation.

NDCG is the objective the weight search optimises. MRR and Hit@K are reported
alongside it as tripwires: a weight configuration that lifts NDCG while dropping
either of them has almost certainly found a degenerate corner of the space rather
than a better ranking.

A "ranking" here is the list of file ids a search returned, best first. The
relevance judgements are a set of file ids (binary relevance) or a mapping from
file id to a graded gain.
"""

from __future__ import annotations

import math
from collections.abc import Iterable, Mapping, Sequence


def _gains(relevant: Iterable[str] | Mapping[str, float]) -> dict[str, float]:
    """Normalise binary or graded relevance into a {file_id: gain} mapping."""
    if isinstance(relevant, Mapping):
        return {str(k): float(v) for k, v in relevant.items()}
    return {str(k): 1.0 for k in relevant}


def dcg(ranking: Sequence[str], relevant: Iterable[str] | Mapping[str, float], k: int | None = None) -> float:
    """Discounted cumulative gain over the first ``k`` results.

    Position 1 is undiscounted; position i contributes gain / log2(i + 1).
    """
    gains = _gains(relevant)
    cut = len(ranking) if k is None else min(k, len(ranking))
    return sum(
        gains.get(str(file_id), 0.0) / math.log2(position + 2)
        for position, file_id in enumerate(ranking[:cut])
    )


def ndcg(ranking: Sequence[str], relevant: Iterable[str] | Mapping[str, float], k: int | None = None) -> float:
    """Normalised DCG in [0, 1]. Returns 0.0 when nothing relevant exists."""
    gains = _gains(relevant)
    if not gains:
        return 0.0
    ideal = sorted(gains.values(), reverse=True)
    cut = len(ideal) if k is None else min(k, len(ideal))
    ideal_dcg = sum(gain / math.log2(position + 2) for position, gain in enumerate(ideal[:cut]))
    if ideal_dcg == 0.0:
        return 0.0
    return dcg(ranking, gains, k) / ideal_dcg


def mrr(ranking: Sequence[str], relevant: Iterable[str] | Mapping[str, float]) -> float:
    """Reciprocal rank of the first relevant result; 0.0 if none appears."""
    gains = _gains(relevant)
    for position, file_id in enumerate(ranking):
        if gains.get(str(file_id), 0.0) > 0.0:
            return 1.0 / (position + 1)
    return 0.0


def hit_at_k(ranking: Sequence[str], relevant: Iterable[str] | Mapping[str, float], k: int = 5) -> float:
    """Fraction of the top ``k`` results that are relevant."""
    if k <= 0:
        return 0.0
    gains = _gains(relevant)
    window = ranking[:k]
    if not window:
        return 0.0
    hits = sum(1 for file_id in window if gains.get(str(file_id), 0.0) > 0.0)
    return hits / len(window)


def evaluate_all(
    ranking: Sequence[str],
    relevant: Iterable[str] | Mapping[str, float],
    k: int = 5,
) -> dict[str, float]:
    """Every metric for one query, so callers cannot accidentally track only NDCG."""
    gains = _gains(relevant)
    return {
        "ndcg": ndcg(ranking, gains, k),
        "mrr": mrr(ranking, gains),
        f"hit@{k}": hit_at_k(ranking, gains, k),
    }


def mean_metrics(per_query: Iterable[Mapping[str, float]]) -> dict[str, float]:
    """Macro-average per-query metric dicts. Missing keys count as zero."""
    rows = list(per_query)
    if not rows:
        return {}
    keys: list[str] = []
    for row in rows:
        for key in row:
            if key not in keys:
                keys.append(key)
    return {key: sum(float(row.get(key, 0.0)) for row in rows) / len(rows) for key in keys}
