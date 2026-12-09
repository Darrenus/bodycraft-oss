"""Weight search: random settings, then a genetic algorithm, over the profiles' weights.

**What is searched.** For the paths *in play* (the four literal paths, or those and the
vector path): the weight of each in each of the four profiles, and ``unit_share`` from
the evaluation grid. A path not in play gets weight 0, so every profile's six weights
still sum to 6 (the convention that keeps max-merged profiles comparable, ``score.py``)
and all of it sits on paths that can score. The segmenter and the question form stay as
the base weights file has them.

**Objective.** Mean NDCG@10 over the questions searched on, as ``bodycraft eval``
computes it for a ``weights`` system: the products are added in the order
``score_files`` adds them, so the scores agree to the last bit and ties break by path in
the same way. Retrieval does not depend on the weights, so it runs once per question
and ``unit_share``; a setting is then scored in milliseconds.

**Method.** Per seed: ``random`` settings drawn uniformly (each profile's weights from a
flat Dirichlet scaled to 6, ``unit_share`` uniformly from the grid), then a genetic
algorithm whose first population is the best of those. Each generation keeps the best
``ELITES`` unchanged and fills the rest with children of tournament-selected parents: a
crossover that takes each profile from one parent or blends the two, then a mutation
that jitters a profile's weights and rescales them to 6, or moves ``unit_share`` one
step. Weights are rounded to 0.001, the largest absorbing the rounding, so a weights
file written from a setting is exactly the setting that was scored. Several seeds run
independently; the best of all runs is the result, and the spread across seeds shows
how much the search is fitting noise.

**Honest estimate.** The best of thousands of settings flatters itself on the questions
it was picked on. ``cross_validate`` repeats the whole search, every seed, once per
fold, on the questions outside that fold, and scores the winner on the fold: every
question then has a score from weights that never saw it. Folds are dealt like the
split (``evaluate.py``): questions kept together stay in one fold, the rest are dealt
kind by kind so each fold holds a share of every kind.
"""

from __future__ import annotations

import random
import re
import sqlite3
from collections import defaultdict
from dataclasses import dataclass, field
from datetime import datetime, timezone
from typing import Dict, Iterable, List, Mapping, Optional, Sequence, Tuple

import numpy as np

from .config import DIMENSIONS, WeightConfig, parse_config
from .evaluate import (
    CUTOFF,
    LITERAL_PATHS,
    UNIT_SHARE_GRID,
    SystemRun,
    _restrict,
    _p,
    question_metrics,
    rank_by_path,
    rrf,
    sign_test_p,
    wins_ties_losses,
)
from .labels import LabelledQuestion
from .metrics import ndcg
from .query import analyze_query
from .retrieve import FileMatch, retrieve

PATH_SETS = {"literal": LITERAL_PATHS, "vector": LITERAL_PATHS + ("vector",)}
TOTAL = 6.0  # every profile's weights sum to this
STEP = 0.001  # weights are multiples of this
ELITES = 2
TOURNAMENT = 3
MUTATE_PROFILE = 0.3  # chance that a child's profile is jittered
MUTATE_SIGMA = 0.5  # standard deviation of the jitter, in weight units
MUTATE_SHARE = 0.15  # chance that a child's unit_share moves one step


# --- candidates: retrieval done once ----------------------------------------------


@dataclass
class Block:
    """Every question's retrieved files at one ``unit_share``, as one rate matrix."""

    rates: np.ndarray  # (rows, 6), DIMENSIONS order, rows grouped by question
    offsets: np.ndarray  # question i owns rows offsets[i]:offsets[i + 1]
    path_rank: np.ndarray  # each row's place among its question's paths, sorted as Python sorts str
    paths: List[List[str]]  # per question, the row paths


def _block(per_question: Sequence[Sequence[FileMatch]]) -> Block:
    rows: List[List[float]] = []
    ranks: List[int] = []
    paths: List[List[str]] = []
    offsets = [0]
    for matches in per_question:
        names = [m.rel_path for m in matches]
        order = {name: n for n, name in enumerate(sorted(names))}
        rows += [[m.rates.get(dim, 0.0) for dim in DIMENSIONS] for m in matches]
        ranks += [order[name] for name in names]
        paths.append(names)
        offsets.append(offsets[-1] + len(matches))
    rates = np.array(rows, dtype=np.float64).reshape(len(rows), len(DIMENSIONS))
    return Block(rates, np.array(offsets), np.array(ranks, dtype=np.int64), paths)


@dataclass
class Candidates:
    """What the search scores: per path set and ``unit_share``, every question's files."""

    questions: List[LabelledQuestion]
    shares: Tuple[float, ...]
    blocks: Dict[Tuple[str, float], Block]  # (path set, unit_share) -> block
    fusion: Dict[str, Dict[str, float]] = field(default_factory=dict)  # bar label -> qid -> NDCG@10


def collect(
    conn: sqlite3.Connection,
    questions: Sequence[LabelledQuestion],
    config: WeightConfig,
    vectors=None,
    shares: Sequence[float] = UNIT_SHARE_GRID,
    bars: Sequence[Tuple[Tuple[str, ...], float]] = (),
) -> Candidates:
    """Retrieve once for every question and ``unit_share``; ``vectors`` adds the vector set.

    The literal set holds what the ``weights`` system of ``bodycraft eval`` sees: files a
    literal path hit, vector rate 0. ``bars`` are rank fusions (paths, ``unit_share``) to
    score per question, for comparison.
    """
    questions = list(questions)
    found: Dict[Tuple[str, float], List[List[FileMatch]]] = defaultdict(list)
    fusion: Dict[str, Dict[str, float]] = defaultdict(dict)
    for q in questions:
        terms = analyze_query(q.question, segmenter=config.segmenter)
        rates = vectors.rates(q.question, config.vector_query) if vectors is not None else None
        for share in shares:
            _, matches = retrieve(conn, terms.terms, terms.pieces, unit_share=share, vector_rates=rates)
            found[("literal", share)].append(_restrict(matches, LITERAL_PATHS) if rates is not None else matches)
            if rates is not None:
                found[("vector", share)].append(matches)
            for paths, at in bars:
                if at == share:
                    ranking = rrf(rank_by_path(matches, dim) for dim in paths)
                    fusion[bar_label(paths, at)][q.qid] = question_metrics(ranking, q.gains)["ndcg@10"]
    return Candidates(questions, tuple(shares), {key: _block(lists) for key, lists in found.items()}, dict(fusion))


def bar_label(paths: Sequence[str], share: float) -> str:
    return f"rrf:{'+'.join(paths)}@{share:g}"


def parse_bar(spec: str, path_set: str) -> Tuple[Tuple[str, ...], float]:
    """``"section,fts,vector@1"`` -> (("section", "fts", "vector"), 1.0)."""
    names, at, share = spec.partition("@")
    paths = tuple(p for p in PATH_SETS[path_set] if p in {n.strip() for n in names.split(",")})
    unknown = [n.strip() for n in names.split(",") if n.strip() not in PATH_SETS[path_set]]
    if unknown or len(paths) < 2 or not at:
        raise ValueError(f"--bar {spec!r}: give two or more of {PATH_SETS[path_set]} and @unit_share")
    value = float(share)
    if value not in UNIT_SHARE_GRID:
        raise ValueError(f"--bar {spec!r}: unit_share must be one of {UNIT_SHARE_GRID}")
    return paths, value


# --- scoring ----------------------------------------------------------------------


def _scores(rates: np.ndarray, weights: np.ndarray) -> np.ndarray:
    """Per row, the best profile's weighted sum, added in ``score_files``'s order."""
    best = None
    for profile in weights:
        total = rates[:, 0] * profile[0]
        for dim in range(1, len(DIMENSIONS)):
            total = total + rates[:, dim] * profile[dim]
        best = total if best is None else np.maximum(best, total)
    return best


def score_questions(block: Block, weights: np.ndarray, questions: Sequence[LabelledQuestion], which: Iterable[int]):
    """NDCG@10 of questions ``which`` (indices) under full weights (profiles x 6)."""
    scores = _scores(block.rates, weights)
    out = {}
    for i in which:
        a, b = block.offsets[i], block.offsets[i + 1]
        top = np.lexsort((block.path_rank[a:b], -scores[a:b]))[:CUTOFF]
        out[questions[i].qid] = ndcg([block.paths[i][j] for j in top], questions[i].gains, CUTOFF)
    return out


def config_weights(config: WeightConfig) -> np.ndarray:
    """A weights file's profiles as a matrix, in the sorted order ``score_files`` uses."""
    return np.array([[config.profiles[name][dim] for dim in DIMENSIONS] for name in sorted(config.profiles)])


# --- settings ---------------------------------------------------------------------


@dataclass(frozen=True)
class Setting:
    weights: Tuple[Tuple[float, ...], ...]  # profile x path in play
    share: int  # index into the unit_share grid

    def key(self) -> Tuple:
        return (self.weights, self.share)


def round_profile(row: np.ndarray) -> Tuple[float, ...]:
    """Multiples of ``STEP`` summing to ``TOTAL``; the largest weight absorbs the rounding."""
    row = np.maximum(np.asarray(row, dtype=np.float64), 0.0)
    if row.sum() <= 0:
        row = np.ones_like(row)
    row = row * (TOTAL / row.sum())
    units = np.round(row / STEP).astype(np.int64)
    units[int(np.argmax(units))] += int(round(TOTAL / STEP)) - int(units.sum())
    return tuple(round(int(u) * STEP, 3) for u in units)


def full_weights(setting: Setting, play: Sequence[str]) -> np.ndarray:
    weights = np.zeros((len(setting.weights), len(DIMENSIONS)))
    for d, dim in enumerate(play):
        weights[:, DIMENSIONS.index(dim)] = [row[d] for row in setting.weights]
    return weights


@dataclass
class SearchSettings:
    random: int = 400
    population: int = 40
    generations: int = 40
    profiles: Tuple[str, ...] = ("balanced", "multi", "precise", "semantic")


@dataclass
class RunResult:
    seed: int
    best: Setting
    fitness: float  # mean NDCG@10 on the questions searched on
    random_best: float  # best after the random stage alone
    evaluated: int  # distinct settings scored


class _Search:
    """One seeded run: random stage, then the genetic algorithm."""

    def __init__(self, cands: Candidates, path_set: str, which: Sequence[int], settings: SearchSettings, seed: int):
        self.cands, self.play, self.which = cands, PATH_SETS[path_set], list(which)
        self.path_set, self.settings, self.seed = path_set, settings, seed
        self.rng = np.random.default_rng(seed)
        self.cache: Dict[Tuple, float] = {}

    def fitness(self, setting: Setting) -> float:
        key = setting.key()
        if key not in self.cache:
            block = self.cands.blocks[(self.path_set, self.cands.shares[setting.share])]
            scores = score_questions(block, full_weights(setting, self.play), self.cands.questions, self.which)
            self.cache[key] = sum(scores.values()) / len(scores)
        return self.cache[key]

    def draw(self) -> Setting:
        rows = tuple(round_profile(self.rng.dirichlet(np.ones(len(self.play)))) for _ in self.settings.profiles)
        return Setting(rows, int(self.rng.integers(len(self.cands.shares))))

    def child(self, a: Setting, b: Setting) -> Setting:
        rows = []
        for row_a, row_b in zip(a.weights, b.weights):
            pick = self.rng.random()
            if pick < 0.25:
                row = np.array(row_a)
            elif pick < 0.5:
                row = np.array(row_b)
            else:
                mix = self.rng.random()
                row = mix * np.array(row_a) + (1 - mix) * np.array(row_b)
            if self.rng.random() < MUTATE_PROFILE:
                row = row + self.rng.normal(0.0, MUTATE_SIGMA, len(row))
            rows.append(round_profile(row))
        share = a.share if self.rng.random() < 0.5 else b.share
        if self.rng.random() < MUTATE_SHARE:
            share = int(min(max(share + (1 if self.rng.random() < 0.5 else -1), 0), len(self.cands.shares) - 1))
        return Setting(tuple(rows), share)

    def tournament(self, population: List[Setting], fit: List[float]) -> Setting:
        picks = self.rng.integers(len(population), size=TOURNAMENT)
        best = min(picks, key=lambda i: (-fit[i], i))
        return population[best]

    def run(self) -> RunResult:
        s = self.settings
        drawn = [self.draw() for _ in range(s.random)]
        fit = [self.fitness(x) for x in drawn]
        order = sorted(range(len(drawn)), key=lambda i: (-fit[i], i))
        best, best_fit = drawn[order[0]], fit[order[0]]
        random_best = best_fit
        population = [drawn[i] for i in order[: s.population]]
        fit = [fit[i] for i in order[: s.population]]
        for _ in range(s.generations):
            ranked = sorted(range(len(population)), key=lambda i: (-fit[i], i))
            nxt = [population[i] for i in ranked[:ELITES]]
            while len(nxt) < s.population:
                nxt.append(self.child(self.tournament(population, fit), self.tournament(population, fit)))
            population, fit = nxt, [self.fitness(x) for x in nxt]
            for x, f in zip(population, fit):
                if f > best_fit:
                    best, best_fit = x, f
        return RunResult(self.seed, best, best_fit, random_best, len(self.cache))


def search(
    cands: Candidates, path_set: str, seeds: Sequence[int], settings: SearchSettings, which: Optional[Sequence[int]] = None
) -> Tuple[RunResult, List[RunResult]]:
    """Every seed's run on questions ``which`` (default all); the best run (a tie goes to the lower seed) and all runs."""
    which = range(len(cands.questions)) if which is None else which
    runs = [_Search(cands, path_set, which, settings, seed).run() for seed in seeds]
    return min(runs, key=lambda r: (-r.fitness, r.seed)), runs


# --- cross-validation ---------------------------------------------------------------


def make_folds(
    questions: Sequence[LabelledQuestion], k: int, seed: int, together: Iterable[Iterable[str]] = ()
) -> List[List[str]]:
    """``k`` folds: each group in ``together`` whole into the smallest fold, then kind by kind."""
    ids = {q.qid: q.qtype for q in questions}
    if not 2 <= k <= len(ids):
        raise ValueError(f"cannot make {k} folds of {len(ids)} questions")
    groups = [sorted(set(g) & set(ids)) for g in together]
    groups = sorted(g for g in groups if len(g) > 1)
    rng = random.Random(seed)
    folds: List[List[str]] = [[] for _ in range(k)]
    rng.shuffle(groups)
    for group in groups:
        folds[min(range(k), key=lambda i: (len(folds[i]), i))].extend(group)
    grouped = {qid for g in groups for qid in g}
    by_kind: Dict[str, List[str]] = defaultdict(list)
    for qid, kind in ids.items():
        if qid not in grouped:
            by_kind[kind].append(qid)
    for kind in sorted(by_kind):
        members = sorted(by_kind[kind])
        rng.shuffle(members)
        for qid in members:
            n = min(range(k), key=lambda i: (sum(ids[q] == kind for q in folds[i]), len(folds[i]), i))
            folds[n].append(qid)
    return [sorted(f, key=lambda q: (len(q), q)) for f in folds]


@dataclass
class FoldResult:
    test: List[str]
    chosen: RunResult  # best run on the other folds
    train_fitness: float
    test_scores: Dict[str, float]  # qid -> NDCG@10 of the chosen weights


def cross_validate(
    cands: Candidates, path_set: str, folds: Sequence[Sequence[str]], seeds: Sequence[int], settings: SearchSettings
) -> List[FoldResult]:
    index = {q.qid: i for i, q in enumerate(cands.questions)}
    play = PATH_SETS[path_set]
    out = []
    for test in folds:
        train = [index[q.qid] for q in cands.questions if q.qid not in set(test)]
        chosen, _ = search(cands, path_set, seeds, settings, train)
        block = cands.blocks[(path_set, cands.shares[chosen.best.share])]
        scores = score_questions(block, full_weights(chosen.best, play), cands.questions, [index[q] for q in test])
        out.append(FoldResult(list(test), chosen, chosen.fitness, scores))
    return out


# --- weights files and the report ---------------------------------------------------


def weights_file(base: Mapping, setting: Setting, path_set: str, shares: Sequence[float], note: str) -> Dict:
    """``base`` (a decoded weights file) with the searched weights, ``unit_share`` and vector switch."""
    play = PATH_SETS[path_set]
    names = sorted(base["profiles"])
    profiles = {}
    for name, row in zip(names, setting.weights):
        scores = {dim: 0.0 for dim in DIMENSIONS}
        scores.update(dict(zip(play, row)))
        profiles[name] = {"scores": scores}
    raw = {k: v for k, v in base.items() if not k.startswith("_")}
    raw.update(
        {"_note": note, "profiles": profiles, "params": {**base.get("params", {}), "unit_share": shares[setting.share]}}
    )
    raw["vector"] = "vector" in play
    parse_config(raw)  # never write a file that would not load
    return raw


def _mean(values: Iterable[float]) -> float:
    values = list(values)
    return sum(values) / len(values)


def _run(name: str, scores: Mapping[str, float]) -> SystemRun:
    run = SystemRun(name, None, "")
    run.per_question = {q: {"ndcg@10": v} for q, v in scores.items()}
    return run


def _versus(a: Mapping[str, float], b: Mapping[str, float], qids: Sequence[str]) -> str:
    w, t, l = wins_ties_losses(_run("a", a), _run("b", b), qids)
    return f"{w}/{t}/{l} | {_p(sign_test_p(w, l))}"


def render_report(
    *,
    path_set: str,
    cands: Candidates,
    configured: Mapping[str, float],
    chosen: RunResult,
    runs: Sequence[RunResult],
    folds: Sequence[FoldResult],
    settings: SearchSettings,
    sources: Mapping[str, str],
    written: Mapping[int, str],
) -> str:
    play = PATH_SETS[path_set]
    qids = [q.qid for q in cands.questions]
    shares = cands.shares
    lines = [
        f"# Weight search: {path_set} paths, tuning half",
        "",
        f"- date: {datetime.now(timezone.utc).date().isoformat()}",
        f"- labels: `{sources['labels']}`, digest `{sources['digest']}`; {len(qids)} questions (tuning half of `{sources['split']}`)",
        f"- index: `{sources['db']}`; base weights: `{sources['config']}`, digest `{sources['base_digest']}`, segmenter {sources['segmenter']}",
        *([f"- vectors: {sources['vectors']}"] if sources.get("vectors") else []),
        f"- searched: the weights of {', '.join(play)} in each of the profiles {', '.join(settings.profiles)} "
        f"(each profile sums to {TOTAL:g}; other paths 0), and unit_share from {', '.join(f'{v:g}' for v in shares)}",
        f"- per seed: {settings.random} random settings, then {settings.generations} generations of {settings.population} "
        f"(elites {ELITES}, tournament {TOURNAMENT}); seeds {', '.join(str(r.seed) for r in runs)}; "
        f"{len(folds)}-fold cross-validation, fold seed {sources['fold_seed']}",
        "",
        "## On all questions of the half",
        "",
        "Mean NDCG@10 of the best setting each seed found. These are the questions the weights were picked on, "
        "so they flatter the search; see the cross-validated estimate below.",
        "",
        "| seed | after the random stage | best | unit_share | settings scored | weights file |",
        "|---|---|---|---|---|---|",
    ]
    for r in runs:
        mark = " (chosen)" if r is chosen else ""
        lines.append(
            f"| {r.seed}{mark} | {r.random_best:.3f} | {r.fitness:.3f} | {shares[r.best.share]:g} | {r.evaluated} "
            f"| `{written.get(r.seed, '')}` |"
        )
    best = [r.fitness for r in runs]
    spread = float(np.std(best)) if len(best) > 1 else 0.0
    lines += [
        "",
        f"Across seeds: mean {_mean(best):.3f}, standard deviation {spread:.3f}, range {min(best):.3f} to {max(best):.3f}. "
        f"The configured weights score {_mean(configured.values()):.3f} on the same questions.",
        "",
        "Weights of the chosen setting, and the range of each weight across the seeds' best settings:",
        "",
        "| profile | " + " | ".join(play) + " |",
        "|---|" + "---|" * len(play),
    ]
    for p, name in enumerate(settings.profiles):
        cells = []
        for d in range(len(play)):
            values = [r.best.weights[p][d] for r in runs]
            cells.append(f"{chosen.best.weights[p][d]:.3f} ({min(values):.2f}–{max(values):.2f})")
        lines.append(f"| {name} | " + " | ".join(cells) + " |")

    oof = {q: s for f in folds for q, s in f.test_scores.items()}
    lines += [
        "",
        "## Cross-validated estimate",
        "",
        "Each fold's questions are scored with the weights the whole search (every seed) picked on the other folds, "
        "so no question is scored by weights that saw it. W/T/L counts questions on which the out-of-fold "
        "weights scored a higher, equal or lower NDCG@10.",
        "",
        "| fold | questions | best on the other folds | unit_share | NDCG@10 on the fold |",
        "|---|---|---|---|---|",
    ]
    for n, f in enumerate(folds, 1):
        lines.append(
            f"| {n} | {', '.join(f.test)} | {f.train_fitness:.3f} (seed {f.chosen.seed}) "
            f"| {shares[f.chosen.best.share]:g} | {_mean(f.test_scores.values()):.3f} |"
        )
    lines += [
        "",
        "| out-of-fold weights against | its NDCG@10 | out-of-fold NDCG@10 | W/T/L | p |",
        "|---|---|---|---|---|",
        f"| configured weights | {_mean(configured[q] for q in qids):.3f} | {_mean(oof[q] for q in qids):.3f} | "
        + _versus(oof, configured, qids) + " |",
    ]
    for label, scores in cands.fusion.items():
        lines.append(
            f"| {label} | {_mean(scores[q] for q in qids):.3f} | {_mean(oof[q] for q in qids):.3f} | "
            + _versus(oof, scores, qids) + " |"
        )
    lines += [
        "",
        f"In-sample best {chosen.fitness:.3f} against out-of-fold {_mean(oof[q] for q in qids):.3f}: "
        "the difference is what picking the best of many settings on these questions adds by itself.",
    ]
    return "\n".join(lines) + "\n"


SEED_LIST = re.compile(r"^\s*\d+(\s*,\s*\d+)*\s*$")


def parse_seeds(text: str) -> List[int]:
    if not SEED_LIST.match(text):
        raise ValueError(f"--seeds {text!r}: give comma-separated integers")
    seeds = [int(part) for part in text.split(",")]
    if len(set(seeds)) != len(seeds):
        raise ValueError("--seeds: each seed once")
    return seeds
