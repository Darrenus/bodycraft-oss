"""Full-text lookup that works for Chinese, English and mixed text.

The index uses SQLite's ``trigram`` tokenizer, which indexes every run of three
characters. A query is therefore a substring match, with no word segmentation and
no dictionary, so ``屈服强度`` is found inside ``车门内板的屈服强度要求`` and
``B柱加强`` inside ``车身B柱加强板``. The default ``unicode61`` tokenizer cannot do
this: it treats an unbroken run of Chinese characters as one token, so only the
whole run matches.

The trade-off: a trigram index cannot answer a term shorter than three characters,
and two-character words are common in Chinese (``车门``, ``密封``). Those terms fall
back to a substring scan of the chunk table. It returns the same rows, more slowly
and without a BM25 score. English terms match as substrings too, so ``yield`` also
finds ``yields``; for part numbers and identifiers that is usually what is wanted.
"""

from __future__ import annotations

import sqlite3
from typing import List, Optional, Tuple

# Shortest term the trigram index can answer.
MIN_INDEXED_CHARS = 3


def _fts_string(term: str) -> str:
    """Quote a term as an FTS5 string so operators and punctuation are literal."""
    return '"' + term.replace('"', '""') + '"'


def like_pattern(term: str) -> str:
    """A LIKE pattern matching ``term`` literally anywhere in the text."""
    escaped = term.replace("\\", "\\\\").replace("%", "\\%").replace("_", "\\_")
    return f"%{escaped}%"


def find_chunks(
    conn: sqlite3.Connection, term: str, limit: int = 50
) -> List[Tuple[int, Optional[float]]]:
    """Chunks whose text contains ``term``, best first, as ``(chunk_id, bm25)`` pairs.

    Terms of three or more characters use the trigram index and are ranked by BM25
    (in SQLite, lower is better). Shorter terms fall back to a substring scan; their
    score is ``None`` and they come back in document order.
    """
    term = term.strip()
    if not term:
        return []
    if len(term) >= MIN_INDEXED_CHARS:
        rows = conn.execute(
            "SELECT rowid, bm25(chunk_fts) FROM chunk_fts WHERE chunk_fts MATCH ? "
            "ORDER BY bm25(chunk_fts) LIMIT ?",
            (_fts_string(term), limit),
        ).fetchall()
        return [(int(row[0]), float(row[1])) for row in rows]
    rows = conn.execute(
        "SELECT chunk_id FROM file_chunks WHERE chunk_text LIKE ? ESCAPE '\\' "
        "ORDER BY chunk_id LIMIT ?",
        (like_pattern(term), limit),
    ).fetchall()
    return [(int(row[0]), None) for row in rows]


def match_chunks(conn: sqlite3.Connection, term: str) -> List[Tuple[int, int]]:
    """Every chunk whose text contains ``term``, as ``(chunk_id, file_id)`` pairs.

    Unlike ``find_chunks`` this has no limit and no ranking: retrieval needs the
    complete set, both to see which terms occur together in one chunk and to count
    how many files a term occurs in.
    """
    term = term.strip()
    if not term:
        return []
    if len(term) >= MIN_INDEXED_CHARS:
        rows = conn.execute(
            "SELECT fc.chunk_id, fc.file_id FROM chunk_fts "
            "JOIN file_chunks AS fc ON fc.chunk_id = chunk_fts.rowid "
            "WHERE chunk_fts MATCH ?",
            (_fts_string(term),),
        ).fetchall()
    else:
        rows = conn.execute(
            "SELECT chunk_id, file_id FROM file_chunks WHERE chunk_text LIKE ? ESCAPE '\\'",
            (like_pattern(term),),
        ).fetchall()
    return [(int(row[0]), int(row[1])) for row in rows]
