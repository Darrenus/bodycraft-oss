"""Four scoring strategies and the cross-strategy merge.

Each strategy (a *profile* in ``strategy_weights.json``) scores every retrieved file as
a weighted sum of its six match rates:

    score(file, profile) = sum over dimensions of weight[profile][dim] * rate[dim]

The merge keeps, per file, the best score across profiles and records which profile
won. Different kinds of question are then served by the strategy that suits them: a
question naming a document is won by ``precise``, a paraphrase by ``semantic`` once the
vector path exists. Max-merging is only fair if the profiles' scores share a scale,
which is why every shipped profile's weights sum to the same total.

The output carries its own explanation: each file's per-dimension contributions under
the winning profile add up to its score.
"""

from __future__ import annotations

from dataclasses import dataclass, field
from typing import Dict, Iterable, List

from .config import DIMENSIONS, WeightConfig
from .retrieve import FileMatch


@dataclass
class ScoredFile:
    file_id: int
    rel_path: str
    score: float
    winner: str  # the profile that gave the best score
    rates: Dict[str, float]
    contributions: Dict[str, float]  # weight * rate per dimension, under the winner
    profile_scores: Dict[str, float]
    matched: Dict[str, List[str]] = field(default_factory=dict)

    @property
    def hit_paths(self) -> List[str]:
        return [dim for dim in DIMENSIONS if self.rates.get(dim, 0.0) > 0.0]


def score_files(matches: Iterable[FileMatch], config: WeightConfig) -> List[ScoredFile]:
    """Score, merge and rank. Ties are broken by path so the order is deterministic."""
    profiles = sorted(config.profiles)  # fixed order, so ties between profiles are stable
    scored: List[ScoredFile] = []
    for match in matches:
        profile_scores = {
            name: sum(config.profiles[name][dim] * match.rates.get(dim, 0.0) for dim in DIMENSIONS)
            for name in profiles
        }
        winner = max(profiles, key=lambda name: profile_scores[name])
        weights = config.profiles[winner]
        scored.append(
            ScoredFile(
                file_id=match.file_id,
                rel_path=match.rel_path,
                score=profile_scores[winner],
                winner=winner,
                rates=dict(match.rates),
                contributions={dim: weights[dim] * match.rates.get(dim, 0.0) for dim in DIMENSIONS},
                profile_scores=profile_scores,
                matched=dict(match.matched),
            )
        )
    scored.sort(key=lambda f: (-f.score, f.rel_path))
    return scored
