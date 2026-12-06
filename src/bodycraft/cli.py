"""Command line: build an index, then search it and see why each file ranked where it did.

    bodycraft index CORPUS_DIR --db index.db
    bodycraft search "如何配置 Pod 的资源限制" --db index.db
    bodycraft search --db index.db          # one query per line from stdin, or a prompt

In the prompt mode the weights file is re-read whenever it changes, so the effect of a
weight edit shows up on the next query.
"""

from __future__ import annotations

import argparse
import json
import sys
from pathlib import Path
from typing import List, Optional, Sequence, TextIO

from .fts import like_pattern
from .ingest import DEFAULT_MAX_CHUNK_CHARS, ingest_corpus
from .schema import connect
from .search import SearchResult, Searcher

DEFAULT_CONFIG = Path(__file__).resolve().parents[2] / "config" / "strategy_weights.json"
SHOWN = (("file_name", "name"), ("file_path", "path"), ("section", "sect"), ("fts", "fts"))
SNIPPET_CHARS = 70


def _snippet(searcher: Searcher, file_id: int, terms: Sequence[str]) -> Optional[str]:
    """A short excerpt around the first full-text hit of the most informative term."""
    for term in terms:
        row = searcher.conn.execute(
            "SELECT chunk_text FROM file_chunks WHERE file_id = ? AND chunk_text LIKE ? ESCAPE '\\' "
            "ORDER BY ordinal LIMIT 1",
            (file_id, like_pattern(term)),
        ).fetchone()
        if row is None:
            continue
        text = " ".join(row[0].split())
        at = text.casefold().find(term.casefold())
        start = max(0, at - SNIPPET_CHARS // 3)
        excerpt = text[start : start + SNIPPET_CHARS]
        return ("…" if start > 0 else "") + excerpt + ("…" if start + SNIPPET_CHARS < len(text) else "")
    return None


def _print_result(result: SearchResult, searcher: Searcher, top: int, out: TextIO) -> None:
    weights = result.term_weights
    terms = sorted((t for t in weights if weights[t] > 0), key=weights.get, reverse=True)
    unmatched = [t for t in weights if weights[t] == 0]
    out.write(f"query    {result.query}\n")
    if not weights:
        out.write("terms    (none: the query has no searchable terms)\n\n")
        return
    out.write("terms    " + (" · ".join(f"{t} ×{weights[t]:.2f}" for t in terms) or "(none found)") + "\n")
    if unmatched:
        out.write("unfound  " + " · ".join(unmatched) + "\n")
    out.write(f"weights  {result.config_digest}   {len(result.results)} files matched\n\n")
    if not result.results:
        return
    header = "  #  score  winner    " + "  ".join(f"{label:>4}" for _, label in SHOWN) + "  file\n"
    out.write(header)
    for rank, file in enumerate(result.top(top), start=1):
        cells = "  ".join(f"{file.contributions[dim]:4.2f}" for dim, _ in SHOWN)
        out.write(f"{rank:3d}  {file.score:5.2f}  {file.winner:<8}  {cells}  {file.rel_path}\n")
        snippet = _snippet(searcher, file.file_id, [t for t in terms if t in file.matched.get("fts", [])])
        if snippet:
            out.write(f"{'':13}{snippet}\n")
    out.write("\ncolumns are weight × match rate under the winning profile; they add up to the score.\n")
    out.write("vector and graph paths are not built yet and contribute 0.\n\n")


def _result_json(result: SearchResult, top: int) -> dict:
    return {
        "query": result.query,
        "term_weights": result.term_weights,
        "config_digest": result.config_digest,
        "search_id": result.search_id,
        "matched": len(result.results),
        "results": [
            {
                "rank": rank,
                "path": f.rel_path,
                "score": f.score,
                "winner": f.winner,
                "contributions": f.contributions,
                "match_rates": f.rates,
                "matched_terms": f.matched,
                "profile_scores": f.profile_scores,
            }
            for rank, f in enumerate(result.top(top), start=1)
        ],
    }


def _cmd_index(args: argparse.Namespace, out: TextIO) -> int:
    with connect(args.db) as conn:
        stats = ingest_corpus(conn, args.corpus, max_chunk_chars=args.max_chunk_chars)
    out.write(
        f"indexed {stats.files} files: {stats.sections} sections, {stats.chunks} chunks"
        + (f"; removed {stats.removed} files no longer in the corpus" if stats.removed else "")
        + f" -> {args.db}\n"
    )
    return 0


def _cmd_search(args: argparse.Namespace, out: TextIO, stdin: TextIO) -> int:
    if not Path(args.db).exists():
        out.write(f"no index at {args.db}; run `bodycraft index CORPUS_DIR --db {args.db}` first\n")
        return 2
    if not Path(args.config).exists():
        out.write(f"no weights file at {args.config}; pass --config\n")
        return 2

    with Searcher(args.db, args.config) as searcher:

        def run(query: str) -> None:
            result = searcher.search(query, log=not args.no_log)
            if searcher.config_store.last_error is not None:
                out.write(
                    f"warning: weights file is invalid, still using {result.config_digest}: "
                    f"{searcher.config_store.last_error}\n"
                )
            if args.json:
                out.write(json.dumps(_result_json(result, args.top), ensure_ascii=False) + "\n")
            else:
                _print_result(result, searcher, args.top, out)

        if args.query:
            run(args.query)
            return 0
        interactive = stdin.isatty()
        while True:
            if interactive:
                out.write("query> ")
                out.flush()
            line = stdin.readline()
            if not line:
                break
            if line.strip():
                run(line.strip())
    return 0


def build_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(prog="bodycraft", description=__doc__.split("\n\n")[0])
    sub = parser.add_subparsers(dest="command", required=True)

    index = sub.add_parser("index", help="index every Markdown file under a folder")
    index.add_argument("corpus", help="corpus root folder")
    index.add_argument("--db", default="index.db", help="index file (default: index.db)")
    index.add_argument("--max-chunk-chars", type=int, default=DEFAULT_MAX_CHUNK_CHARS)

    search = sub.add_parser("search", help="search the index; no query reads queries from stdin")
    search.add_argument("query", nargs="?", help="the question; omit for one query per input line")
    search.add_argument("--db", default="index.db", help="index file (default: index.db)")
    search.add_argument("--config", default=str(DEFAULT_CONFIG), help="weights file")
    search.add_argument("--top", type=int, default=10, help="results to show (default: 10)")
    search.add_argument("--no-log", action="store_true", help="do not write this search to search_log")
    search.add_argument("--json", action="store_true", help="one JSON object per query")
    return parser


def main(argv: Optional[List[str]] = None, out: TextIO = sys.stdout, stdin: TextIO = sys.stdin) -> int:
    args = build_parser().parse_args(argv)
    if args.command == "index":
        return _cmd_index(args, out)
    return _cmd_search(args, out, stdin)
