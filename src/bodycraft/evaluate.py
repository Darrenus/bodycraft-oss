"""Run a labelled question set against the index and compare ranking systems.

**Tuning and held-out halves.** The confirmed questions (``labels.py``) are split once
into two halves, stratified by question type. Settings are chosen by looking at the
tuning half only; the held-out half is run to report them, and nothing is chosen from
its numbers. Questions that ask for the same thing in different words are kept in the
same half, so a setting chosen on one wording is not scored on the other. The split
is saved to a file together with the fingerprint of the questions it covers. That file is
never overwritten, and evaluation refuses to run when those questions no longer match it:
labels are frozen before any result is seen, because a label edited after seeing results
is fitted to them. For the same reason the seed is drawn once; re-drawing it until the
halves look favourable would defeat the split.

**Adding questions later.** Questions confirmed after a split was made are not in it and
do not disturb it, so earlier reports can still be reproduced. They join through a new
split that *extends* the old one (``extend_split``): every question already split stays
in its half, and only the new ones are dealt. Re-splitting everything instead could move
a question that settings were chosen on into the held-out half, where it would then
score those settings.

**Systems.**

- ``file_name``, ``file_path``, ``section``, ``fts``: one retrieval path alone, files
  ranked by that path's match rate.
- ``rrf``: reciprocal rank fusion of those four rankings (Cormack, Clarke and
  Büttcher, 2009), the usual baseline for combining rankers without weights: each
  file scores the sum over paths of ``1 / (60 + rank)``.
- ``weights``: the configured profiles and max-merge from ``score.py``, which is what
  ``bodycraft search`` ranks by.
- ``rrf:<paths>``, on request: rank fusion over a subset of the paths, e.g.
  ``rrf:section+fts``. Plain ``rrf`` gives every path an equal vote, including paths that
  alone almost never find a relevant page; a subset shows whether that is what costs it.
- With vectors (``vector.py``), on request: ``vector``, the vector path alone, its
  question embedded in the configured form; ``vector:<form>`` for each other form asked
  for; ``weights+vector``, the configured profiles with the vector path's rates added;
  and ``vector`` becomes a path that ``rrf:<paths>`` can fuse. Plain ``rrf`` and
  ``weights`` stay the four literal paths, so reports made before the vector path existed
  can still be reproduced.
- With the entity graph (``graph.py``), on request: ``graph``, the graph path alone, and
  ``weights+graph``, the configured profiles with the graph path's rates added; ``graph``
  becomes a path that ``rrf:<paths>`` can fuse. Each system sees only its own paths:
  ``weights+vector`` does not see the graph, nor ``weights+graph`` the vectors.

**Other weights files.** ``weights:<name>`` scores with another weights file (for
instance one written by the weight search, ``tune.py``) at that file's own
``unit_share``, segmenter and vector and graph switches, next to the configured weights.

**Ablation**, on request: each component of the configured weights switched off in turn,
everything else kept, at the configured ``unit_share`` and segmenter. A path is switched
off by taking out its rates, so a file that only it found leaves the candidates and the
other weights stay as they are (``weights-fts``); a profile, by dropping it from the
max-merge (``weights-precise``). With vectors, the same is done to ``weights+vector``
(``weights+vector-vector`` is then ``weights`` by another route), and with the graph to
``weights+graph``. Each is reported against the system it was taken from, not against
the configured weights.

**Pairs.** The main table compares every system with the configured weights. Any other
comparison can be named in advance, ``first,second`` with ``system@unit_share`` on each
side where the system depends on it (e.g. ``vector:plain,vector`` or
``rrf:section+fts+vector@1,rrf:section+fts@1``), and is reported with its own wins, ties,
losses and sign test, so a comparison fixed before a run is computed by the same code as
everything else.

``section``, ``fts``, ``rrf`` and ``weights`` depend on ``unit_share`` and are run at
every value asked for. ``file_name``, ``file_path``, ``vector`` and ``graph`` do not, and are run once. Every
system can also be run under more than one query segmenter (``query.py``), to compare
how Chinese questions are split.

**Metrics.** NDCG@10 with graded gains is the objective; MRR, Hit@1, Hit@10 and
Precision@10 are tripwires (``metrics.py``). Ties are broken by path, as the scorer
does. A single path ties often, because a short query yields few distinct rates, so
``ties@1`` counts the questions whose first place was shared: where it is high, Hit@1
and MRR partly measure the alphabet.
"""

from __future__ import annotations

import json
import math
import random
import sqlite3
from collections import defaultdict
from dataclasses import dataclass, field, replace
from datetime import datetime, timezone
from pathlib import Path
from typing import Dict, Iterable, List, Mapping, Optional, Sequence, Set, Tuple

from .config import PARAMS, WeightConfig
from .labels import LabelledQuestion, confirmed, labels_digest
from .metrics import hit_at_k, mean_metrics, mrr, ndcg, precision_at_k
from .query import SEGMENTERS, analyze_query
from .retrieve import LITERAL_PATHS, FileMatch, retrieve
from .score import score_files

RRF_K = 60
CUTOFF = 10
UNIT_SHARE_GRID = (0.0, 0.25, 0.5, 0.75, 1.0)
SHARE_FREE = ("file_name", "file_path", "vector", "graph")  # paths whose rates do not depend on unit_share
VECTOR_PATHS = LITERAL_PATHS + ("vector",)
GRAPH_PATHS = LITERAL_PATHS + ("graph",)
ALL_PATHS = LITERAL_PATHS + ("vector", "graph")
SYSTEMS = LITERAL_PATHS + ("vector", "graph", "rrf", "weights", "weights+vector", "weights+graph")
FUSION_PREFIX = "rrf:"
VARIANT_PREFIX = "vector:"
WEIGHTS_PREFIX = "weights:"
ABLATION_BASES = ("weights+vector", "weights+graph", "weights")  # longest first, so a name parses to its own base


def fusion_subsets(paths: Sequence[str]) -> Tuple[Tuple[str, ...], ...]:
    """Every subset of two or more of ``paths``, except the four literal paths, which is plain ``rrf``."""
    return tuple(
        subset
        for subset in (
            tuple(p for n, p in enumerate(paths) if mask >> n & 1) for mask in range(1, 2 ** len(paths))
        )
        if len(subset) >= 2 and subset != LITERAL_PATHS
    )


# every subset of the literal paths, as before the vector path existed
ALL_FUSIONS: Tuple[Tuple[str, ...], ...] = fusion_subsets(LITERAL_PATHS)
HALVES = ("tuning", "heldout")
METRICS = ("ndcg@10", "mrr", "hit@1", "hit@10", "p@10")

Ranking = List[Tuple[str, float]]  # (rel_path, score), best first


# --- the split -------------------------------------------------------------------


class SplitError(ValueError):
    """The split file does not belong to these labels."""


@dataclass
class Split:
    seed: int
    labels_digest: str
    halves: Dict[str, List[str]]  # half -> question ids, sorted
    together: List[List[str]] = field(default_factory=list)  # groups kept in one half
    extends: Optional[Dict[str, str]] = None  # {"file", "labels_digest"} of the split this one keeps


def split_ids(split: Split) -> Set[str]:
    """Every question id the split assigns to a half."""
    return {qid for ids in split.halves.values() for qid in ids}


def make_split(
    questions: Iterable[LabelledQuestion], seed: int, together: Iterable[Iterable[str]] = ()
) -> Split:
    """Split the confirmed questions into two halves, stratified by type.

    Each group in ``together`` goes whole into the half that is smaller at that point.
    The remaining questions are then dealt type by type, in an order shuffled by a
    generator seeded with ``seed``, each to the half holding fewer questions of its
    type; a tie goes to the smaller half, then to the tuning half.
    """
    questions = list(questions)
    halves, groups = _deal(questions, seed, together, kept={})
    return Split(seed, labels_digest(questions), halves, groups)


def extend_split(
    parent: Split,
    questions: Iterable[LabelledQuestion],
    seed: int,
    together: Iterable[Iterable[str]] = (),
    parent_file: str = "",
    into: Optional[str] = None,
) -> Split:
    """A split of every confirmed question that keeps ``parent``'s halves as they are.

    The questions in ``parent`` must be unchanged (``check_split``). Each stays in its
    half; the questions confirmed since are dealt as ``make_split`` deals them, counting
    the kept questions too, so the combined halves stay balanced by type. A group in
    ``together`` that includes a kept question goes whole into that question's half.

    ``into`` puts every new question in one half instead, e.g. a batch written to be a
    fresh test set (``heldout``), evaluated on its own with ``--only-new``. The seed is
    then unused, and a group may not tie a new question to a kept one in the other half.
    """
    questions = list(questions)
    check_split(parent, questions)
    kept = {qid: half for half, ids in parent.halves.items() for qid in ids}
    new = [q.qid for q in confirmed(questions) if q.qid not in kept]
    if not new:
        raise ValueError("no confirmed questions beyond those already split")
    if into is not None:
        if into not in HALVES:
            raise ValueError(f"no half {into!r}; use one of {HALVES}")
        groups = sorted(sorted(set(group)) for group in together)
        for group in groups:
            if any(qid in kept and kept[qid] != into for qid in group) and any(qid not in kept for qid in group):
                raise ValueError(f"cannot keep {group} together: some are in another half than {into}")
        halves, groups = _deal(questions, seed, groups, kept={**kept, **{qid: into for qid in new}})
    else:
        halves, groups = _deal(questions, seed, together, kept=kept)
    groups = sorted(parent.together + groups)
    origin = {"file": parent_file, "labels_digest": parent.labels_digest}
    return Split(seed, labels_digest(questions), halves, groups, origin)


def _deal(
    questions: List[LabelledQuestion], seed: int, together: Iterable[Iterable[str]], kept: Mapping[str, str]
) -> Tuple[Dict[str, List[str]], List[List[str]]]:
    """Halves holding the ``kept`` assignments plus every other confirmed question."""
    qtype = {q.qid: q.qtype for q in confirmed(questions)}
    groups = sorted(sorted(set(group)) for group in together)
    seen: Set[str] = set()
    for group in groups:
        unknown = [qid for qid in group if qid not in qtype]
        if unknown:
            raise ValueError(f"cannot keep {unknown} together: not confirmed questions")
        if seen & set(group):
            raise ValueError(f"{sorted(seen & set(group))} appear in more than one group")
        seen.update(group)
        if len({kept[qid] for qid in group if qid in kept}) > 1:
            raise ValueError(f"cannot keep {group} together: they were split into different halves")

    rng = random.Random(seed)
    halves: Dict[str, List[str]] = {half: [qid for qid in kept if kept[qid] == half] for half in HALVES}
    order = list(groups)
    rng.shuffle(order)
    for group in order:
        anchor = [kept[qid] for qid in group if qid in kept]
        target = anchor[0] if anchor else min(HALVES, key=lambda h: (len(halves[h]), HALVES.index(h)))
        halves[target].extend(qid for qid in group if qid not in kept)

    by_type: Dict[str, List[str]] = defaultdict(list)
    for qid, kind in qtype.items():
        if qid not in seen and qid not in kept:
            by_type[kind].append(qid)
    for kind in sorted(by_type):
        ids = sorted(by_type[kind])
        rng.shuffle(ids)
        for qid in ids:
            half = min(
                HALVES,
                key=lambda h: (sum(qtype[q] == kind for q in halves[h]), len(halves[h]), HALVES.index(h)),
            )
            halves[half].append(qid)
    return {h: sorted(ids, key=_natural) for h, ids in halves.items()}, groups


def _natural(qid: str) -> Tuple[str, int, str]:
    """Sort key that puts q99 before q100."""
    head = qid.rstrip("0123456789")
    digits = qid[len(head):]
    return (head, int(digits) if digits else -1, qid)


def save_split(path: str | Path, split: Split) -> None:
    """Write the split. Refuses to replace an existing file: a split is made once."""
    payload = {
        "_note": "Made once, before any evaluation ran. Do not edit or re-draw; see evaluate.py.",
        "seed": split.seed,
        "labels_digest": split.labels_digest,
        "together": split.together,
        **({"extends": split.extends} if split.extends else {}),
        **split.halves,
    }
    with open(path, "x", encoding="utf-8") as handle:  # "x" fails if the file exists
        json.dump(payload, handle, ensure_ascii=False, indent=2)
        handle.write("\n")


def load_split(path: str | Path) -> Split:
    raw = json.loads(Path(path).read_text(encoding="utf-8"))
    return Split(
        int(raw["seed"]),
        str(raw["labels_digest"]),
        {half: list(raw[half]) for half in HALVES},
        [list(group) for group in raw.get("together", [])],
        raw.get("extends"),
    )


def check_split(split: Split, questions: Iterable[LabelledQuestion]) -> None:
    """Raise ``SplitError`` unless the questions the split covers are confirmed and unchanged.

    Questions confirmed after the split was made are not covered and do not affect it.
    """
    ids = split_ids(split)
    current = labels_digest(q for q in questions if q.qid in ids)
    if current != split.labels_digest:
        raise SplitError(
            f"the confirmed labels have changed since the split was made "
            f"(split {split.labels_digest}, labels now {current}); labels are frozen once split"
        )


# --- rankings --------------------------------------------------------------------


def rank_by_path(matches: Iterable[FileMatch], dim: str) -> Ranking:
    """Files the path ``dim`` hit, by its match rate; ties broken by path."""
    hits = [(m.rel_path, m.rates[dim]) for m in matches if m.rates.get(dim, 0.0) > 0.0]
    return sorted(hits, key=lambda hit: (-hit[1], hit[0]))


def rrf(rankings: Iterable[Ranking], k: int = RRF_K) -> Ranking:
    """Reciprocal rank fusion: each file scores the sum of ``1 / (k + rank)`` over rankings."""
    scores: Dict[str, float] = defaultdict(float)
    for ranking in rankings:
        for position, (path, _) in enumerate(ranking, start=1):
            scores[path] += 1.0 / (k + position)
    return sorted(scores.items(), key=lambda hit: (-hit[1], hit[0]))


def first_relevant(ranking: Ranking, gains: Mapping[str, float]) -> Optional[int]:
    """1-based rank of the first relevant file, or None if none was retrieved."""
    for position, (path, _) in enumerate(ranking, start=1):
        if gains.get(path, 0.0) > 0.0:
            return position
    return None


def _tied_at_first(ranking: Ranking) -> bool:
    return len(ranking) > 1 and math.isclose(ranking[0][1], ranking[1][1], rel_tol=1e-9, abs_tol=1e-12)


def question_metrics(ranking: Ranking, gains: Mapping[str, float]) -> Dict[str, float]:
    paths = [path for path, _ in ranking]
    return {
        "ndcg@10": ndcg(paths, gains, CUTOFF),
        "mrr": mrr(paths, gains),
        "hit@1": hit_at_k(paths, gains, 1),
        "hit@10": hit_at_k(paths, gains, CUTOFF),
        "p@10": precision_at_k(paths, gains, CUTOFF),
    }


# --- running ---------------------------------------------------------------------


@dataclass
class SystemRun:
    system: str
    unit_share: Optional[float]  # None for systems that do not depend on it
    segmenter: str = "bigram"
    per_question: Dict[str, Dict[str, float]] = field(default_factory=dict)
    first_hit: Dict[str, Optional[int]] = field(default_factory=dict)
    tied: Set[str] = field(default_factory=set)  # questions whose first place was shared

    @property
    def label(self) -> str:
        label = self.system if self.unit_share is None else f"{self.system} u={self.unit_share:g}"
        return label if self.segmenter == "bigram" else f"{label} [{self.segmenter}]"

    def mean(self, qids: Optional[Iterable[str]] = None) -> Dict[str, float]:
        chosen = self.per_question if qids is None else {q: self.per_question[q] for q in qids}
        return mean_metrics(chosen.values())


def evaluate(
    conn: sqlite3.Connection,
    questions: Sequence[LabelledQuestion],
    config: WeightConfig,
    unit_shares: Sequence[float] = UNIT_SHARE_GRID,
    segmenters: Optional[Sequence[str]] = None,
    fusions: Sequence[Sequence[str]] = (),
    vectors=None,
    vector_queries: Optional[Sequence[str]] = None,
    other_weights: Sequence[Tuple[str, WeightConfig]] = (),
    ablate: bool = False,
    graph=None,
) -> List[SystemRun]:
    """Every system on every question, ordered by system, ``unit_share`` and segmenter.

    ``segmenters`` defaults to the configured one. ``fusions`` adds rank fusion over each
    given subset of paths. ``vectors`` (a ``vector.VectorSearch``) adds the vector systems;
    ``vector_queries`` lists the question forms to run, the first being the one the other
    vector systems use (default: the configured form). ``graph`` (a ``graph.GraphIndex``)
    adds the graph systems. ``ablate`` adds each component of the configured weights
    switched off in turn (``ablation_systems``). Searches are not logged: an evaluation is
    not usage.
    """
    segmenters = list(segmenters or [config.segmenter])
    fusions = [tuple(subset) for subset in fusions]
    if any("vector" in subset for subset in fusions) and vectors is None:
        raise ValueError("fusing the vector path needs vectors")
    if any("graph" in subset for subset in fusions) and graph is None:
        raise ValueError("fusing the graph path needs the entity graph")
    forms = list(dict.fromkeys(vector_queries or [config.vector_query])) if vectors is not None else []
    vector_rates = {(q.qid, form): vectors.rates(q.question, form) for q in questions for form in forms}
    graph_rates = {q.qid: graph.rates(q.question) for q in questions} if graph is not None else {}
    outside = bool(forms) or graph is not None  # paths that join files without the terms
    for name, other in other_weights:
        if other.params["unit_share"] not in unit_shares:
            raise ValueError(f"weights:{name} uses unit_share {other.params['unit_share']:g}, which this run does not try")
        if other.segmenter not in segmenters:
            raise ValueError(f"weights:{name} uses segmenter {other.segmenter}, which this run does not try")
        if other.vector and (not forms or other.vector_query != forms[0]):
            raise ValueError(f"weights:{name} turns the vector path on; run with --vector and question form {other.vector_query}")
        if other.graph and graph is None:
            raise ValueError(f"weights:{name} turns the graph path on; run with --graph")
    configured = config.params["unit_share"]
    if ablate:
        ablation_systems(config)  # refuses ambiguous names before anything runs
        if configured not in unit_shares or config.segmenter not in segmenters:
            raise ValueError("ablation runs at the configured unit_share and segmenter; include them")
    dropped = {name: replace(config, profiles={k: v for k, v in config.profiles.items() if k != name}) for name in config.profiles}
    runs: Dict[Tuple[str, Optional[float], str], SystemRun] = {}

    def record(system: str, share: Optional[float], seg: str, q: LabelledQuestion, ranking: Ranking) -> None:
        run = runs.setdefault((system, share, seg), SystemRun(system, share, seg))
        run.per_question[q.qid] = question_metrics(ranking, q.gains)
        run.first_hit[q.qid] = first_relevant(ranking, q.gains)
        if _tied_at_first(ranking):
            run.tied.add(q.qid)

    for seg in segmenters:
        analyzed = {q.qid: analyze_query(q.question, segmenter=seg) for q in questions}
        for i, share in enumerate(unit_shares):
            for q in questions:
                terms = analyzed[q.qid]
                rates = vector_rates[(q.qid, forms[0])] if forms else None
                _, matches = retrieve(
                    conn, terms.terms, terms.pieces, unit_share=share, vector_rates=rates,
                    graph_rates=graph_rates.get(q.qid),
                )
                paths = LITERAL_PATHS + (("vector",) if forms else ()) + (("graph",) if graph is not None else ())
                by_path = {dim: rank_by_path(matches, dim) for dim in paths}
                for dim in paths:
                    if dim not in SHARE_FREE:
                        record(dim, share, seg, q, by_path[dim])
                    elif i == 0:
                        record(dim, None, seg, q, by_path[dim])
                if i == 0:
                    for form in forms[1:]:
                        record(VARIANT_PREFIX + form, None, seg, q, vectors.ranking(vector_rates[(q.qid, form)]))
                record("rrf", share, seg, q, rrf(by_path[dim] for dim in LITERAL_PATHS))
                for subset in fusions:
                    free = all(dim in SHARE_FREE for dim in subset)
                    if not free or i == 0:
                        record(fusion_name(subset), None if free else share, seg, q, rrf(by_path[d] for d in subset))
                literal = _restrict(matches, LITERAL_PATHS) if outside else matches
                with_vector = _restrict(matches, VECTOR_PATHS) if forms else []
                with_graph = _restrict(matches, GRAPH_PATHS) if graph is not None else []
                record("weights", share, seg, q, [(f.rel_path, f.score) for f in score_files(literal, config)])
                if forms:
                    record("weights+vector", share, seg, q, [(f.rel_path, f.score) for f in score_files(with_vector, config)])
                if graph is not None:
                    record("weights+graph", share, seg, q, [(f.rel_path, f.score) for f in score_files(with_graph, config)])
                for name, other in other_weights:
                    if other.segmenter == seg and other.params["unit_share"] == share:
                        own = LITERAL_PATHS + (("vector",) if other.vector else ()) + (("graph",) if other.graph else ())
                        seen = _restrict(matches, own) if outside else matches
                        record(WEIGHTS_PREFIX + name, None, seg, q, [(f.rel_path, f.score) for f in score_files(seen, other)])
                if ablate and share == configured and seg == config.segmenter:
                    bases = (
                        [("weights", literal, LITERAL_PATHS)]
                        + ([("weights+vector", with_vector, VECTOR_PATHS)] if forms else [])
                        + ([("weights+graph", with_graph, GRAPH_PATHS)] if graph is not None else [])
                    )
                    for base, seen, in_play in bases:
                        for dim in in_play:
                            scored = score_files(_without(seen, dim, in_play), config)
                            record(f"{base}-{dim}", share, seg, q, [(f.rel_path, f.score) for f in scored])
                        if len(config.profiles) > 1:
                            for name in sorted(config.profiles):
                                scored = score_files(seen, dropped[name])
                                record(f"{base}-{name}", share, seg, q, [(f.rel_path, f.score) for f in scored])

    order = {system: n for n, system in enumerate(SYSTEMS)}

    def rank(r: SystemRun) -> Tuple[float, str, float, int]:
        if r.system.startswith(FUSION_PREFIX):
            place = order["rrf"] + 0.5
        elif r.system.startswith(VARIANT_PREFIX):
            place = order["vector"] + 0.5
        elif r.system.startswith(WEIGHTS_PREFIX):
            place = len(SYSTEMS) - 0.5  # after every base system
        elif ablation_of(r.system):
            place = order[ablation_of(r.system)[0]] + 0.25
        else:
            place = order[r.system]
        return (place, r.system, -1.0 if r.unit_share is None else r.unit_share, segmenters.index(r.segmenter))

    return sorted(runs.values(), key=rank)


def ablation_systems(config: WeightConfig, vector: bool = False, graph: bool = False) -> Tuple[str, ...]:
    """The names ``ablate`` adds: each path, then each profile, left out of each base system."""
    clash = sorted(set(config.profiles) & set(ALL_PATHS))
    if clash:
        raise ValueError(f"a profile named like a path ({', '.join(clash)}) would make ablation names ambiguous")
    bases = (
        (("weights", LITERAL_PATHS),)
        + ((("weights+vector", VECTOR_PATHS),) if vector else ())
        + ((("weights+graph", GRAPH_PATHS),) if graph else ())
    )
    names: List[str] = []
    for base, paths in bases:
        names += [f"{base}-{dim}" for dim in paths]
        if len(config.profiles) > 1:
            names += [f"{base}-{name}" for name in sorted(config.profiles)]
    return tuple(names)


def ablation_of(system: str) -> Optional[Tuple[str, str]]:
    """``"weights+vector-fts"`` -> ``("weights+vector", "fts")``; None for a system that is not an ablation."""
    for base in ABLATION_BASES:
        if system.startswith(base + "-"):
            return base, system[len(base) + 1:]
    return None


def _without(matches: Iterable[FileMatch], dim: str, paths: Sequence[str]) -> List[FileMatch]:
    """The candidates with one path switched off: its rate taken out, and the files that only it found gone."""
    rest = [p for p in paths if p != dim]
    return [
        FileMatch(m.file_id, m.rel_path, {**m.rates, dim: 0.0}, {d: t for d, t in m.matched.items() if d != dim})
        for m in matches
        if any(m.rates.get(p, 0.0) > 0.0 for p in rest)
    ]


def _restrict(matches: Iterable[FileMatch], paths: Sequence[str]) -> List[FileMatch]:
    """What a system that uses only ``paths`` sees: the files they hit, with the other paths' rates taken out.

    ``_restrict(matches, LITERAL_PATHS)`` is what ``weights`` saw before the vector and graph paths existed.
    """
    out = [dim for dim in ALL_PATHS if dim not in paths]
    return [
        FileMatch(
            m.file_id,
            m.rel_path,
            {**m.rates, **{dim: 0.0 for dim in out}},
            {d: t for d, t in m.matched.items() if d not in out},
        )
        for m in matches
        if any(m.rates.get(dim, 0.0) > 0.0 for dim in paths)
    ]


def fusion_name(paths: Sequence[str]) -> str:
    return FUSION_PREFIX + "+".join(paths)


def parse_fusions(specs: Sequence[str], paths: Sequence[str] = LITERAL_PATHS) -> List[Tuple[str, ...]]:
    """``["all"]`` -> every subset of ``paths``; ``["section,fts"]`` -> that subset, in path order."""
    chosen: List[Tuple[str, ...]] = []
    for spec in specs:
        if spec.strip() == "all":
            chosen.extend(fusion_subsets(paths))
            continue
        names = [part.strip() for part in spec.split(",") if part.strip()]
        unknown = [name for name in names if name not in paths]
        if unknown:
            needs = [f"the {dim} path needs --{dim}" for dim in ("vector", "graph") if dim in unknown]
            hint = f" ({'; '.join(needs)})" if needs else ""
            raise ValueError(f"unknown path {unknown} in --rrf-paths; use {tuple(paths)}{hint}")
        subset = tuple(p for p in paths if p in names)
        if len(subset) < 2:
            raise ValueError(f"--rrf-paths {spec!r}: fusion needs at least two paths")
        if subset == LITERAL_PATHS:
            raise ValueError("--rrf-paths: all four literal paths is plain rrf, which always runs")
        chosen.append(subset)
    return list(dict.fromkeys(chosen))


def best_fusion(
    runs: Iterable[SystemRun], qids: Iterable[str], segmenter: str, require: Optional[str] = None
) -> Optional[SystemRun]:
    """The fusion run with the highest mean NDCG@10; ties go to fewer paths, then the lower unit_share.

    ``require`` keeps only the fusions that include that path.
    """
    qids = list(qids)
    candidates = [
        r
        for r in runs
        if r.system.startswith(FUSION_PREFIX)
        and r.segmenter == segmenter
        and (require is None or require in r.system[len(FUSION_PREFIX):].split("+"))
    ]
    if not candidates:
        return None
    return max(
        candidates,
        key=lambda r: (
            round(r.mean(qids)["ndcg@10"], 9),
            -r.system.count("+"),
            -(r.unit_share if r.unit_share is not None else -1.0),
        ),
    )


def parse_segmenters(text: Optional[str], configured: str) -> List[str]:
    """``"bigram,jieba"`` -> the names, configured one first; empty means just the configured one."""
    names = [configured] + [part.strip() for part in (text or "").split(",") if part.strip()]
    unknown = [name for name in names if name not in SEGMENTERS]
    if unknown:
        raise ValueError(f"unknown segmenter {unknown}; use {SEGMENTERS}")
    return list(dict.fromkeys(names))


def parse_unit_shares(text: str, configured: float) -> List[float]:
    """``"0,0.5,1"`` -> sorted values, always including the configured one."""
    low, high, _ = PARAMS["unit_share"]
    values = {configured}
    for part in text.split(","):
        if part.strip():
            value = float(part)
            if not low <= value <= high:
                raise ValueError(f"unit_share {value} is outside [{low}, {high}]")
            values.add(value)
    return sorted(values)


Pair = Tuple[Tuple[str, Optional[float]], Tuple[str, Optional[float]]]


def share_free(system: str) -> bool:
    """Whether ``system`` is run once rather than at every ``unit_share``."""
    if system.startswith(FUSION_PREFIX):
        return all(dim in SHARE_FREE for dim in system[len(FUSION_PREFIX):].split("+"))
    return system in SHARE_FREE or system.startswith((VARIANT_PREFIX, WEIGHTS_PREFIX))


def parse_pairs(specs: Sequence[str]) -> List[Pair]:
    """``["vector:plain,vector", "weights+vector@0.5,weights@0.5"]`` -> ((system, unit_share), (system, unit_share))."""
    pairs: List[Pair] = []
    for spec in specs:
        sides = [part.strip() for part in spec.split(",")]
        if len(sides) != 2 or not all(sides):
            raise ValueError(f"--pair {spec!r}: name two systems, first,second")
        parsed = []
        for side in sides:
            system, at, share = side.partition("@")
            try:
                parsed.append((system, float(share) if at else None))
            except ValueError:
                raise ValueError(f"--pair {spec!r}: {share!r} is not a unit_share") from None
        pairs.append((parsed[0], parsed[1]))
    return pairs


def check_pairs(pairs: Sequence[Pair], systems: Iterable[str], unit_shares: Sequence[float]) -> None:
    """Every side of every pair names a system that will run, at a ``unit_share`` it runs at."""
    systems = set(systems)
    for pair in pairs:
        for system, share in pair:
            if system not in systems:
                raise ValueError(f"--pair: no system {system!r} in this run; it has {', '.join(sorted(systems))}")
            if share_free(system) and share is not None:
                raise ValueError(f"--pair: {system} does not depend on unit_share; leave out @{share:g}")
            if not share_free(system) and share not in unit_shares:
                raise ValueError(
                    f"--pair: give {system} a unit_share this run tries (@{', @'.join(f'{v:g}' for v in unit_shares)})"
                )


def pair_label(system: str, share: Optional[float]) -> str:
    return system if share is None else f"{system} u={share:g}"


def best_share(
    runs: Iterable[SystemRun], system: str, configured: float, qids: Iterable[str], segmenter: str = "bigram"
) -> Optional[float]:
    """The ``unit_share`` with the highest mean NDCG@10 on ``qids``; ties go to the configured value, then the lower."""
    qids = list(qids)
    candidates = [r for r in runs if r.system == system and r.segmenter == segmenter and r.unit_share is not None]
    if not candidates:
        return None
    best = max(candidates, key=lambda r: (round(r.mean(qids)["ndcg@10"], 9), r.unit_share == configured, -r.unit_share))
    return best.unit_share


# --- the report ------------------------------------------------------------------


def wins_ties_losses(run: SystemRun, reference: SystemRun, qids: Iterable[str]) -> Tuple[int, int, int]:
    """Per question, how often ``run`` scored a higher, equal or lower NDCG@10 than ``reference``."""
    wins = ties = losses = 0
    for qid in qids:
        a, b = run.per_question[qid]["ndcg@10"], reference.per_question[qid]["ndcg@10"]
        if math.isclose(a, b, abs_tol=1e-9):
            ties += 1
        elif a > b:
            wins += 1
        else:
            losses += 1
    return wins, ties, losses


def sign_test_p(wins: int, losses: int) -> float:
    """Two-sided exact sign test on wins against losses, ties left out: the chance of a split
    at least this lopsided if either side were equally likely to win each question."""
    n = wins + losses
    if n == 0:
        return 1.0
    tail = sum(math.comb(n, k) for k in range(min(wins, losses) + 1)) / 2 ** n
    return min(1.0, 2 * tail)


def _p(value: float) -> str:
    if value < 0.001:
        return "< 0.001"
    return f"{value:.3f}" if value < 0.01 else f"{value:.2f}"


def _cell(run: SystemRun, qids: Sequence[str], qtypes: Mapping[str, str], qtype: str) -> str:
    chosen = [q for q in qids if qtypes[q] == qtype]
    return f"{run.mean(chosen)['ndcg@10']:.3f}" if chosen else "–"


def render_report(
    runs: Sequence[SystemRun],
    questions: Sequence[LabelledQuestion],
    *,
    half: str,
    split: Split,
    config: WeightConfig,
    sources: Mapping[str, str],
    detail: bool = False,
    pairs: Sequence[Pair] = (),
) -> str:
    """A Markdown report of ``runs`` on the questions of ``half``."""
    configured = config.params["unit_share"]
    every_run = {(r.system, r.unit_share): r for r in runs if r.segmenter == config.segmenter}
    fused = [r for r in runs if r.system.startswith(FUSION_PREFIX) and r.segmenter == config.segmenter]
    ablated = [r for r in runs if ablation_of(r.system) and r.segmenter == config.segmenter]
    runs = [r for r in runs if not r.system.startswith(FUSION_PREFIX) and not ablation_of(r.system)]
    segmenters = list(dict.fromkeys(r.segmenter for r in runs))
    compared = len(segmenters) > 1

    def name(run: SystemRun) -> str:
        return f"{run.system} ({run.segmenter})" if compared else run.system

    qids = [q.qid for q in questions]
    qtypes = {q.qid: q.qtype for q in questions}
    lines = [
        f"# Evaluation: {half} half",
        "",
        f"- date: {datetime.now(timezone.utc).date().isoformat()}",
        f"- labels: `{sources['labels']}`, digest `{split.labels_digest}`; {len(qids)} questions in this half"
        + (f"; {sources['outside']} confirmed questions are not in this split" if sources.get("outside") else ""),
        *([f"- subset: {sources['subset']}"] if sources.get("subset") else []),
        f"- split: `{sources['split']}`, seed {split.seed}"
        + (f"; extends `{split.extends['file']}` (digest `{split.extends['labels_digest']}`)" if split.extends else ""),
        f"- index: `{sources['db']}`, {sources['files']} files",
        f"- weights: `{sources['config']}`, digest `{config.digest}`; configured unit_share {configured:g}, "
        f"segmenter {config.segmenter}" + (f"; compared: {', '.join(segmenters)}" if compared else ""),
        *([f"- vectors: {sources['vectors']}"] if sources.get("vectors") else []),
        *([f"- graph: {sources['graph']}"] if sources.get("graph") else []),
        *([f"- other weights: {sources['others']}"] if sources.get("others") else []),
        "",
    ]
    if half == "heldout":
        lines += ["Held-out half: these are the numbers to report. Nothing is to be chosen from them.", ""]
    lines += [
        "NDCG@10 is the objective; MRR, Hit@1, Hit@10 and P@10 are tripwires. ties@1 counts "
        "questions whose first place was shared and then broken by path. W/T/L compares each "
        f"system's NDCG@10 question by question with the configured weights at unit_share {configured:g}"
        + (f" and segmenter {config.segmenter}" if compared else "")
        + ": on a few dozen questions, a gap in the means that rests on two or three questions is not a finding. "
        "p is a two-sided sign test on the wins and losses, ties left out; with many rows, some small p values "
        "are expected by chance.",
        "",
        "| system | unit_share | " + ("segmenter | " if compared else "") + "NDCG@10 | MRR | Hit@1 | Hit@10 | P@10 | ties@1 | W/T/L | p |",
        "|---|---|" + ("---|" if compared else "") + "---|---|---|---|---|---|---|---|",
    ]
    reference = next(
        r for r in runs if r.system == "weights" and r.unit_share == configured and r.segmenter == config.segmenter
    )
    for run in runs:
        m = run.mean(qids)
        share = "–" if run.unit_share is None else f"{run.unit_share:g}"
        tied = sum(1 for q in qids if q in run.tied)
        if run is reference:
            wtl = p_cell = "–"
        else:
            w, t, l = wins_ties_losses(run, reference, qids)
            wtl, p_cell = f"{w}/{t}/{l}", _p(sign_test_p(w, l))
        lines.append(
            f"| {run.system} | {share} | " + (f"{run.segmenter} | " if compared else "")
            + f"{m['ndcg@10']:.3f} | {m['mrr']:.3f} | {m['hit@1']:.3f} "
            f"| {m['hit@10']:.3f} | {m['p@10']:.3f} | {tied}/{len(qids)} | {wtl} | {p_cell} |"
        )

    if fused:
        lines += [
            "",
            "## Rank fusion over chosen paths",
            "",
            f"Each row fuses only the paths it names (segmenter {config.segmenter}); W/T/L and p compare it with "
            "the configured weights, as above.",
            "",
            "| paths | unit_share | NDCG@10 | MRR | Hit@1 | Hit@10 | P@10 | W/T/L | p |",
            "|---|---|---|---|---|---|---|---|---|",
        ]
        for run in fused:
            m = run.mean(qids)
            w, t, l = wins_ties_losses(run, reference, qids)
            share = "–" if run.unit_share is None else f"{run.unit_share:g}"
            lines.append(
                f"| {run.system[len(FUSION_PREFIX):]} | {share} | {m['ndcg@10']:.3f} | {m['mrr']:.3f} | {m['hit@1']:.3f} "
                f"| {m['hit@10']:.3f} | {m['p@10']:.3f} | {w}/{t}/{l} | {_p(sign_test_p(w, l))} |"
            )
        if half == "tuning":
            best = best_fusion(fused, qids, config.segmenter)
            share = "–" if best.unit_share is None else f"{best.unit_share:g}"
            lines += [
                "",
                f"Best on this half: {best.system[len(FUSION_PREFIX):]} at unit_share {share} "
                "(highest mean NDCG@10; a tie goes to fewer paths, then the lower unit_share).",
            ]
            with_vector = best_fusion(fused, qids, config.segmenter, require="vector")
            if with_vector is not None and with_vector is not best:
                share = "–" if with_vector.unit_share is None else f"{with_vector.unit_share:g}"
                lines.append(
                    f"Best that includes the vector path: {with_vector.system[len(FUSION_PREFIX):]} at unit_share {share}."
                )
            with_graph = best_fusion(fused, qids, config.segmenter, require="graph")
            if with_graph is not None and with_graph is not best:
                share = "–" if with_graph.unit_share is None else f"{with_graph.unit_share:g}"
                lines.append(
                    f"Best that includes the graph path: {with_graph.system[len(FUSION_PREFIX):]} at unit_share {share}."
                )

    if pairs:
        lines += [
            "",
            "## Pairs compared",
            "",
            f"Each row compares two systems named before the run (segmenter {config.segmenter}): W/T/L counts the "
            "questions on which the first scored a higher, equal or lower NDCG@10 than the second.",
            "",
            "| first | second | NDCG@10 first | NDCG@10 second | W/T/L | p |",
            "|---|---|---|---|---|---|",
        ]
        for first, second in pairs:
            a_run, b_run = every_run[first], every_run[second]
            w, t, l = wins_ties_losses(a_run, b_run, qids)
            lines.append(
                f"| {pair_label(*first)} | {pair_label(*second)} | {a_run.mean(qids)['ndcg@10']:.3f} "
                f"| {b_run.mean(qids)['ndcg@10']:.3f} | {w}/{t}/{l} | {_p(sign_test_p(w, l))} |"
            )

    if ablated:
        names = ablation_systems(
            config,
            vector=any(r.system.startswith("weights+vector-") for r in ablated),
            graph=any(r.system.startswith("weights+graph-") for r in ablated),
        )
        ablated.sort(key=lambda r: names.index(r.system))
        lines += [
            "",
            f"## Ablation (unit_share {configured:g})",
            "",
            "Each row switches one component off and keeps everything else. A path is switched off by taking out "
            "its rates, so a file that only it found leaves the candidates; the other weights are not rescaled. A "
            "profile is dropped from the max-merge. W/T/L counts the questions on which the system without the "
            "component scored a higher, equal or lower NDCG@10 than the system it was taken from: its losses are the "
            "questions the component helped, listed under \"worse without\".",
            "",
            "| system | switched off | kind | NDCG@10 with | NDCG@10 without | change | W/T/L | p | worse without | better without |",
            "|---|---|---|---|---|---|---|---|---|---|",
        ]
        for run in ablated:
            base, part = ablation_of(run.system)
            whole = every_run[(base, run.unit_share)]
            better, worse = [], []
            for qid in qids:
                a, b = run.per_question[qid]["ndcg@10"], whole.per_question[qid]["ndcg@10"]
                if not math.isclose(a, b, abs_tol=1e-9):
                    (better if a > b else worse).append(qid)
            with_, without = whole.mean(qids)["ndcg@10"], run.mean(qids)["ndcg@10"]
            lines.append(
                f"| {base} | {part} | {'profile' if part in config.profiles else 'path'} | {with_:.3f} | {without:.3f} "
                f"| {without - with_:+.3f} | {len(better)}/{len(qids) - len(better) - len(worse)}/{len(worse)} "
                f"| {_p(sign_test_p(len(better), len(worse)))} | {', '.join(worse) or '–'} | {', '.join(better) or '–'} |"
            )

    at_configured = [r for r in runs if r.unit_share in (None, configured)]
    if compared:
        others = [seg for seg in segmenters if seg != config.segmenter]
        lines += [
            "",
            f"## Segmenters compared (unit_share {configured:g})",
            "",
            f"W/T/L here compares each system under another segmenter with the same system under {config.segmenter}.",
            "",
            "| system | " + " | ".join(f"NDCG@10 {seg}" for seg in segmenters) + " | "
            + " | ".join(f"{seg} vs {config.segmenter} (W/T/L) | p" for seg in others) + " |",
            "|---|" + "---|" * (len(segmenters) + 2 * len(others)),
        ]
        for system in SYSTEMS:
            by_seg = {r.segmenter: r for r in at_configured if r.system == system}
            if config.segmenter not in by_seg:
                continue
            base = by_seg[config.segmenter]
            cells = [f"{by_seg[seg].mean(qids)['ndcg@10']:.3f}" for seg in segmenters]
            for seg in others:
                w, t, l = wins_ties_losses(by_seg[seg], base, qids)
                cells += [f"{w}/{t}/{l}", _p(sign_test_p(w, l))]
            lines.append(f"| {system} | " + " | ".join(cells) + " |")
    types = sorted(set(qtypes.values()))
    counts = {t: sum(1 for q in qids if qtypes[q] == t) for t in types}
    lines += [
        "",
        f"## NDCG@10 by question type (unit_share {configured:g})",
        "",
        "| system | " + " | ".join(f"{t} ({counts[t]})" for t in types) + " |",
        "|---|" + "---|" * len(types),
    ]
    for run in at_configured + ablated:
        lines.append(f"| {name(run)} | " + " | ".join(_cell(run, qids, qtypes, t) for t in types) + " |")

    if half == "tuning":
        lines += ["", "## Best unit_share on this half", "", "Highest mean NDCG@10; a tie goes to the configured value.", ""]
        for system in SYSTEMS:
            for seg in segmenters:
                share = best_share(runs, system, configured, qids, seg)
                if share is not None:
                    lines.append(f"- {system}" + (f" ({seg})" if compared else "") + f": {share:g}")

    if detail:
        shown = [r for r in at_configured]
        lines += [
            "",
            f"## Per question (unit_share {configured:g})",
            "",
            "Rank of the first relevant page; – means no relevant page was retrieved at all.",
            "",
            "| id | type | " + " | ".join(name(r) for r in shown) + " | question |",
            "|---|---|" + "---|" * len(shown) + "---|",
        ]
        for q in questions:
            ranks = " | ".join("–" if r.first_hit[q.qid] is None else str(r.first_hit[q.qid]) for r in shown)
            lines.append(f"| {q.qid} | {q.qtype} | {ranks} | {q.question} |")
    return "\n".join(lines) + "\n"
