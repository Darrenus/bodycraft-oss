"""The four literal retrieval paths: file name, directory path, section title, full text.

Each path produces, per file, a *match rate* in [0, 1]: the weighted share of the
query's terms it found.

- **file_name** looks in the file name without its extension.
- **file_path** looks in the directory part only. The name is scored on its own
  because a hit there is much stronger evidence, and counting it twice would hide that.
- **section** looks in the file's section titles.
- **fts** looks in the file's text through the trigram index (``fts.py``).

Section and full text can add up a file in two ways, and both lose something:

- *Whole file*: the share of terms found anywhere in the file. A long file mentions
  almost every term somewhere, so on a short query every long file reaches full
  marks and the path stops telling files apart.
- *Best unit*: the share found in the file's best single title or chunk. Terms that
  occur together are stronger evidence, but a file that answers different parts of
  the question in different sections is undersold.

The rate is a blend, ``(1 - unit_share) * whole_file + unit_share * best_unit``, with
``unit_share`` read from the config's ``params``. Which blend ranks best is a question
for the evaluation set, not for intuition.

**Term weights.** An ordinary term is weighted by its inverse document frequency, so a
term found in three files counts for more than one found in three hundred; a file
counts if any path finds the term in it. Pieces cut from a longer Chinese phrase
(``query.py``) all get the same weight, the average over the pieces of that phrase,
because the rarest pieces are the ones straddling two words. A term no path finds
anywhere gets weight 0: it cannot tell files apart, and keeping it would only shrink
every rate.

Name, path and section matching ignore case for every alphabet; full-text matching
ignores case for ASCII letters, which is what SQLite's trigram tokenizer and LIKE do.

**The vector path** (``vector.py``) is computed elsewhere, from the question rather than
its terms, and handed in as ``vector_rates``: a rate per file for the files it hit. Those
files join the candidates even when no literal path found them, which is the point of
the path. **The graph path** (``graph.py``) is handed in the same way, as ``graph_rates``,
from the entities the question names. A dimension without rates is reported as 0.0, so
the scorer always sees all six.
"""

from __future__ import annotations

import math
import sqlite3
from collections import defaultdict
from dataclasses import dataclass, field
from pathlib import PurePosixPath
from typing import Dict, Iterable, List, Mapping, Optional, Sequence, Set, Tuple

from .config import DIMENSIONS, PARAMS
from .fts import like_pattern, match_chunks

LITERAL_PATHS = ("file_name", "file_path", "section", "fts")


@dataclass
class FileMatch:
    """What the retrieval paths found in one file."""

    file_id: int
    rel_path: str
    rates: Dict[str, float]  # dimension -> match rate in [0, 1]
    # dimension -> terms found anywhere in the file by that path
    matched: Dict[str, List[str]] = field(default_factory=dict)

    @property
    def hit_paths(self) -> List[str]:
        return [dim for dim in DIMENSIONS if self.rates.get(dim, 0.0) > 0.0]


def idf(n_files: int, document_frequency: int) -> float:
    """Smoothed inverse document frequency: always positive, larger for rarer terms."""
    return math.log((1 + n_files) / (1 + document_frequency)) + 1.0


def term_weights(
    terms: Sequence[str],
    document_frequency: Mapping[str, int],
    n_files: int,
    pieces: Optional[Mapping[str, Sequence[str]]] = None,
) -> Dict[str, float]:
    """Weights for ``terms``. See "Term weights" in the module docstring."""
    weights = {
        term: idf(n_files, document_frequency[term]) if document_frequency[term] else 0.0
        for term in terms
    }
    for group in (pieces or {}).values():
        found = [p for p in group if weights.get(p, 0.0) > 0.0]
        if found:
            mean = sum(weights[p] for p in found) / len(found)
            for p in found:
                weights[p] = mean
    return weights


def _section_hits(conn: sqlite3.Connection, term: str) -> List[Tuple[int, int]]:
    rows = conn.execute(
        "SELECT section_id, file_id FROM section_index WHERE section_title LIKE ? ESCAPE '\\'",
        (like_pattern(term),),
    ).fetchall()
    return [(int(row[0]), int(row[1])) for row in rows]


def _best_unit(
    units: Mapping[str, Iterable[Tuple[int, int]]], weights: Mapping[str, float], total: float
) -> Dict[int, float]:
    """Per file, the weighted coverage of its best unit (a title or a chunk)."""
    unit_terms: Dict[int, Set[str]] = defaultdict(set)
    unit_file: Dict[int, int] = {}
    for term, pairs in units.items():
        for unit_id, file_id in pairs:
            unit_terms[unit_id].add(term)
            unit_file[unit_id] = file_id
    best: Dict[int, float] = {}
    for unit_id, found in unit_terms.items():
        # fsum is exact, so the rate does not depend on the order a set yields its terms
        # in (which changes with Python's per-process string hashing): files whose best
        # units hold the same terms tie exactly, and the tie is broken by path.
        rate = math.fsum(weights[t] for t in found) / total
        file_id = unit_file[unit_id]
        if rate > best.get(file_id, 0.0):
            best[file_id] = rate
    return best


def retrieve(
    conn: sqlite3.Connection,
    terms: Sequence[str],
    pieces: Optional[Mapping[str, Sequence[str]]] = None,
    unit_share: float = PARAMS["unit_share"][2],
    vector_rates: Optional[Mapping[int, float]] = None,
    graph_rates: Optional[Mapping[int, float]] = None,
) -> Tuple[Dict[str, float], List[FileMatch]]:
    """Run the literal paths for ``terms``, and add the vector and graph paths' rates if given.

    ``pieces`` maps a phrase to the terms that are pieces of it (``AnalyzedQuery.pieces``).
    ``unit_share`` blends whole-file and best-unit rates; see the module docstring.
    ``vector_rates`` maps file ids to the vector path's rates (``vector.py``), and
    ``graph_rates`` to the graph path's (``graph.py``).
    Returns the weight given to each term and one ``FileMatch`` per file that at least
    one path hit, ordered by path.
    """
    terms = [t for t in dict.fromkeys(t.strip() for t in terms) if t]
    outside = bool(vector_rates) or bool(graph_rates)  # paths that do not need the terms
    if not terms and not outside:
        return {}, []

    files = conn.execute("SELECT file_id, rel_path, file_name FROM files").fetchall()
    names = {row[0]: PurePosixPath(row[2]).stem.casefold() for row in files}
    dirs = {row[0]: str(PurePosixPath(row[1]).parent).casefold() for row in files}

    found_in: Dict[str, Dict[str, Set[int]]] = {dim: {} for dim in LITERAL_PATHS}
    section_hits: Dict[str, List[Tuple[int, int]]] = {}
    chunk_hits: Dict[str, List[Tuple[int, int]]] = {}
    document_frequency: Dict[str, int] = {}
    for term in terms:
        folded = term.casefold()
        section_hits[term] = _section_hits(conn, term)
        chunk_hits[term] = match_chunks(conn, term)
        found_in["file_name"][term] = {fid for fid, name in names.items() if folded in name}
        found_in["file_path"][term] = {fid for fid, d in dirs.items() if folded in d}
        found_in["section"][term] = {fid for _, fid in section_hits[term]}
        found_in["fts"][term] = {fid for _, fid in chunk_hits[term]}
        document_frequency[term] = len(set().union(*(found_in[dim][term] for dim in LITERAL_PATHS)))

    weights = term_weights(terms, document_frequency, len(files), pieces)
    total = sum(weights.values())
    if total == 0.0 and not outside:
        return weights, []
    if total == 0.0:  # no term found anywhere: only the vector and graph paths have anything to say
        found_in = {dim: {} for dim in LITERAL_PATHS}
        section_hits, chunk_hits, terms, total = {}, {}, [], 1.0

    whole_file: Dict[str, Dict[int, float]] = {dim: defaultdict(float) for dim in LITERAL_PATHS}
    for dim in LITERAL_PATHS:
        for term in terms:
            for fid in found_in[dim][term]:
                whole_file[dim][fid] += weights[term] / total

    rates: Dict[str, Dict[int, float]] = {
        "file_name": whole_file["file_name"],
        "file_path": whole_file["file_path"],
        "vector": dict(vector_rates or {}),
        "graph": dict(graph_rates or {}),
    }
    for dim, hits in (("section", section_hits), ("fts", chunk_hits)):
        best = _best_unit(hits, weights, total)
        rates[dim] = {
            fid: (1.0 - unit_share) * rate + unit_share * best.get(fid, 0.0)
            for fid, rate in whole_file[dim].items()
        }

    matches: List[FileMatch] = []
    for file_id, rel_path, _ in files:
        file_rates = {dim: 0.0 for dim in DIMENSIONS}
        matched: Dict[str, List[str]] = {}
        for dim in LITERAL_PATHS + ("vector", "graph"):
            rate = rates[dim].get(file_id, 0.0)
            if rate > 0.0:
                file_rates[dim] = min(rate, 1.0)  # guard against float drift past 1
                # the vector and graph paths match the question as a whole, not its terms
                matched[dim] = [t for t in terms if file_id in found_in[dim][t]] if dim in found_in else []
        if matched:
            matches.append(FileMatch(file_id, rel_path, file_rates, matched))
    matches.sort(key=lambda m: m.rel_path)
    return weights, matches
