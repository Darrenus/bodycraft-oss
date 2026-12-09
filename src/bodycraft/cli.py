"""Command line: build an index, then search it and see why each file ranked where it did.

    bodycraft index CORPUS_DIR --db index.db
    bodycraft embed --db index.db           # vectors for the vector path (optional dependencies)
    bodycraft graph CORPUS_DIR --db index.db # the entity graph for the graph path
    bodycraft search "如何配置 Pod 的资源限制" --db index.db
    bodycraft search --db index.db          # one query per line from stdin, or a prompt
    bodycraft labels eval/k8s-zh/questions.md --db index.db   # check a label file
    bodycraft split eval/k8s-zh/questions.md --out eval/k8s-zh/split.json --seed N
    bodycraft split eval/k8s-zh/questions.md --extend eval/k8s-zh/split.json --out eval/k8s-zh/split-2.json --seed N
    bodycraft eval eval/k8s-zh/questions.md --split eval/k8s-zh/split.json --db index.db
    bodycraft eval ... --vector              # add the vector systems
    bodycraft eval ... --graph               # add the graph systems
    bodycraft tune eval/k8s-zh/questions.md --split eval/k8s-zh/split-2.json --db index.db --paths literal --out DIR/literal

In the prompt mode the weights file is re-read whenever it changes, so the effect of a
weight edit shows up on the next query.
"""

from __future__ import annotations

import argparse
import json
import os
import re
import sys
from collections import Counter
from pathlib import Path
from typing import List, Optional, Sequence, TextIO

from .config import VECTOR_QUERIES, load_config
from .evaluate import (
    ALL_PATHS,
    HALVES,
    LITERAL_PATHS,
    UNIT_SHARE_GRID,
    SplitError,
    check_split,
    extend_split,
    VARIANT_PREFIX,
    WEIGHTS_PREFIX,
    ablation_systems,
    check_pairs,
    evaluate,
    fusion_name,
    parse_fusions,
    parse_pairs,
    load_split,
    make_split,
    parse_segmenters,
    parse_unit_shares,
    render_report,
    save_split,
    split_ids,
)
from .fts import like_pattern
from .ingest import DEFAULT_MAX_CHUNK_CHARS, ingest_corpus
from .labels import LabelFileError, confirmed, load_labels, unknown_paths
from .schema import connect
from .search import SearchResult, Searcher

DEFAULT_CONFIG = Path(__file__).resolve().parents[2] / "config" / "strategy_weights.json"
SHOWN = (("file_name", "name"), ("file_path", "path"), ("section", "sect"), ("fts", "fts"))
SHOWN_VECTOR = SHOWN + (("vector", "vec"),)
SHOWN_GRAPH = (("graph", "grph"),)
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
        out.write("terms    (none: the query has no searchable terms)\n")
        if not result.results:  # the vector and graph paths need no terms
            out.write("\n")
            return
    else:
        out.write("terms    " + (" · ".join(f"{t} ×{weights[t]:.2f}" for t in terms) or "(none found)") + "\n")
    if unmatched:
        out.write("unfound  " + " · ".join(unmatched) + "\n")
    out.write(f"weights  {result.config_digest}   {len(result.results)} files matched\n\n")
    if not result.results:
        return
    shown = (SHOWN_VECTOR if result.vector else SHOWN) + (SHOWN_GRAPH if result.graph else ())
    header = "  #  score  winner    " + "  ".join(f"{label:>4}" for _, label in shown) + "  file\n"
    out.write(header)
    for rank, file in enumerate(result.top(top), start=1):
        cells = "  ".join(f"{file.contributions[dim]:4.2f}" for dim, _ in shown)
        out.write(f"{rank:3d}  {file.score:5.2f}  {file.winner:<8}  {cells}  {file.rel_path}\n")
        snippet = _snippet(searcher, file.file_id, [t for t in terms if t in file.matched.get("fts", [])])
        if snippet:
            out.write(f"{'':13}{snippet}\n")
    out.write("\ncolumns are weight × match rate under the winning profile; they add up to the score.\n")
    off = [f"the {name} path" for name, on in (("vector", result.vector), ("graph", result.graph)) if not on]
    if len(off) == 2:
        out.write(f"{off[0]} and {off[1]} are off in this weights file; both contribute 0.\n\n")
    elif off:
        out.write(f"{off[0]} is off in this weights file and contributes 0.\n\n")
    else:
        out.write("\n")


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


def _cmd_embed(args: argparse.Namespace, out: TextIO) -> int:
    if not Path(args.db).exists():
        out.write(f"no index at {args.db}; run `bodycraft index CORPUS_DIR --db {args.db}` first\n")
        return 2
    try:
        from .vector import embed_chunks, make_embedder

        embedder = make_embedder(args.model, args.revision, args.device)
    except (ImportError, RuntimeError, ValueError) as error:
        out.write(f"{error}\n")
        return 2

    def progress(done: int, total: int) -> None:
        if args.progress:
            out.write(f"\r{done}/{total} chunks")
            out.flush()

    with connect(args.db) as conn:
        try:
            stats = embed_chunks(conn, embedder, batch_size=args.batch_size, replace=args.replace, progress=progress)
        except ValueError as error:
            out.write(f"{error}\n")
            return 1
    out.write(
        ("\n" if args.progress and stats.embedded else "")
        + f"embedded {stats.embedded} chunks with {stats.embedder} in {stats.seconds:.1f}s"
        + (f"; {stats.current} were already current" if stats.current else "")
        + f" -> {args.db}\n"
    )
    return 0


def _cmd_graph(args: argparse.Namespace, out: TextIO) -> int:
    if not Path(args.db).exists():
        out.write(f"no index at {args.db}; run `bodycraft index {args.corpus} --db {args.db}` first\n")
        return 2
    from .graph import build_graph

    with connect(args.db) as conn:
        try:
            stats = build_graph(conn, args.corpus, glossary_dir=args.glossary)
        except (OSError, ValueError) as error:  # not the indexed corpus, or no glossary in it
            out.write(f"{error}\n")
            return 1
    unknown = stats.unknown_terms
    out.write(
        f"entities      {stats.entities} glossary entries under {args.glossary}, {stats.names} names\n"
        f"links         {stats.links} on {stats.linked_files} files; {stats.about} to an entry's home page\n"
        f"no home page  {stats.homes_missing} entries link to no page in the corpus\n"
        f"unknown tags  {len(unknown)}" + (f": {', '.join(unknown)}" if unknown else "") + "\n"
        f"digest        {stats.digest} -> {args.db}\n"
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
            try:
                result = searcher.search(query, log=not args.no_log)
            except (ImportError, RuntimeError) as error:  # no vectors, or no model to embed with
                raise _Stop(str(error)) from error
            if searcher.config_store.last_error is not None:
                out.write(
                    f"warning: weights file is invalid, still using {result.config_digest}: "
                    f"{searcher.config_store.last_error}\n"
                )
            if args.json:
                out.write(json.dumps(_result_json(result, args.top), ensure_ascii=False) + "\n")
            else:
                _print_result(result, searcher, args.top, out)

        try:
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
        except _Stop as stop:
            out.write(f"{stop}\n")
            return 2
    return 0


class _Stop(Exception):
    """A search cannot run at all, e.g. the vector path is on and the index has no vectors."""


def _cmd_labels(args: argparse.Namespace, out: TextIO) -> int:
    try:
        questions = load_labels(args.file)
    except LabelFileError as error:
        out.write(f"{args.file}: {len(error.problems)} problem(s)\n")
        out.write("".join(f"  {p}\n" for p in error.problems))
        return 1
    done = confirmed(questions)
    out.write(f"{len(questions)} questions, {len(done)} confirmed\n")
    totals, ticked = Counter(q.qtype for q in questions), Counter(q.qtype for q in done)
    for qtype, count in totals.most_common():
        out.write(f"  {qtype:<13}{count:3d}  ({ticked[qtype]} confirmed)\n")
    gains = [g for q in questions for g in q.gains.values()]
    out.write(f"{len(gains)} judgements: {gains.count(2.0)} graded 2, {gains.count(1.0)} graded 1\n")
    if args.db:
        if not Path(args.db).exists():
            out.write(f"no index at {args.db}\n")
            return 2
        with connect(args.db) as conn:
            missing = unknown_paths(conn, questions)
        for qid, path in missing:
            out.write(f"  {qid}: {path} is not in the index\n")
        if missing:
            return 1
        out.write("every labelled path is in the index\n")
    return 0


def _load_or_report(path: str, out: TextIO):
    try:
        return load_labels(path)
    except LabelFileError as error:
        out.write(f"{path}: {len(error.problems)} problem(s); run `bodycraft labels {path}`\n")
        return None


def _cmd_split(args: argparse.Namespace, out: TextIO) -> int:
    questions = _load_or_report(args.file, out)
    if questions is None:
        return 1
    if not confirmed(questions):
        out.write("no confirmed questions to split\n")
        return 1
    groups = [group.split(",") for group in args.together]
    parent = None
    if args.extend:
        if not Path(args.extend).exists():
            out.write(f"no split file at {args.extend}\n")
            return 2
        parent = load_split(args.extend)
    try:
        if parent is None:
            if args.into:
                raise ValueError("--into needs --extend: it places the questions added since an earlier split")
            split = make_split(questions, args.seed, groups)
        else:
            split = extend_split(
                parent, questions, args.seed, groups, parent_file=Path(args.extend).name, into=args.into
            )
    except SplitError as error:
        out.write(f"{args.extend}: {error}\n")
        return 1
    except ValueError as error:
        out.write(f"{error}\n")
        return 2
    try:
        save_split(args.out, split)
    except FileExistsError:
        out.write(f"{args.out} already exists; a split is made once and never replaced\n")
        return 1
    out.write(
        f"split {sum(len(ids) for ids in split.halves.values())} confirmed questions with seed {args.seed}: "
        + ", ".join(f"{half} {len(split.halves[half])}" for half in HALVES)
        + f"; labels digest {split.labels_digest} -> {args.out}\n"
    )
    if parent is not None:
        out.write(
            f"kept {sum(len(ids) for ids in parent.halves.values())} questions from {Path(args.extend).name} in their halves: "
            + ", ".join(f"{half} {len(parent.halves[half])}" for half in HALVES)
            + "\n"
        )
    return 0


def _shown_path(path: str) -> str:
    """A path for a report that may be published: relative if it can be, never absolute."""
    relative = os.path.relpath(path)
    return Path(path).name if relative.startswith("..") or os.path.isabs(relative) else relative


def _cmd_eval(args: argparse.Namespace, out: TextIO) -> int:
    for path, what in ((args.db, "index"), (args.config, "weights file"), (args.split, "split file")):
        if not Path(path).exists():
            out.write(f"no {what} at {path}\n")
            return 2
    questions = _load_or_report(args.file, out)
    if questions is None:
        return 1
    split = load_split(args.split)
    try:
        check_split(split, questions)
    except SplitError as error:
        out.write(f"{error}\n")
        return 1
    config = load_config(args.config)
    try:
        shares = parse_unit_shares(args.unit_share, config.params["unit_share"])
        segmenters = parse_segmenters(args.segmenter, config.segmenter)
        on = {"vector": args.vector, "graph": args.graph}
        fusions = parse_fusions(args.rrf_paths, tuple(p for p in ALL_PATHS if on.get(p, True)))
        forms = [config.vector_query] + [f.strip() for f in (args.vector_query or "").split(",") if f.strip()]
        unknown = [form for form in forms if form not in VECTOR_QUERIES]
        if unknown:
            raise ValueError(f"unknown --vector-query {unknown}; use {VECTOR_QUERIES}")
        if args.vector_query and not args.vector:
            raise ValueError("--vector-query needs --vector")
        others = _other_weights(args.weights)
        shares = sorted(set(shares) | {other.params["unit_share"] for _, other, _ in others})
        pairs = parse_pairs(args.pair)
        systems = (
            LITERAL_PATHS
            + tuple(p for p in ("vector", "graph") if on[p])
            + ("rrf", "weights")
            + tuple(f"weights+{p}" for p in ("vector", "graph") if on[p])
            + tuple(map(fusion_name, fusions))
        )
        systems += tuple(WEIGHTS_PREFIX + name for name, _, _ in others)
        systems += tuple(VARIANT_PREFIX + form for form in list(dict.fromkeys(forms))[1:] if args.vector)
        systems += ablation_systems(config, args.vector, args.graph) if args.ablate else ()
        check_pairs(pairs, systems, shares)
    except ValueError as error:
        out.write(f"{error}\n")
        return 2
    chosen = set(split.halves[args.half])
    half = [q for q in questions if q.qid in chosen]
    subset = ""
    if args.only_new:
        if not split.extends:
            out.write("--only-new needs a split made with `bodycraft split --extend`\n")
            return 2
        parent_path = Path(args.split).parent / split.extends["file"]
        if not parent_path.exists():
            out.write(f"no split file at {parent_path}, which {args.split} extends\n")
            return 2
        parent = load_split(parent_path)
        if parent.labels_digest != split.extends["labels_digest"]:
            out.write(f"{parent_path} is not the split that {args.split} extends\n")
            return 1
        earlier = split_ids(parent)
        half = [q for q in half if q.qid not in earlier]
        subset = f"only the questions added after `{split.extends['file']}`; the rest of this half is left out"
    covered = split_ids(split)
    outside = [q for q in confirmed(questions) if q.qid not in covered]
    vector_note = graph_note = ""
    with connect(args.db) as conn:
        n_files = conn.execute("SELECT COUNT(*) FROM files").fetchone()[0]
        try:
            graph = None
            if args.graph:
                from .graph import GraphIndex

                graph = GraphIndex.load(conn)
                graph_note = graph.describe()
            vectors = None
            if args.vector:
                from .vector import VECTOR_TOP_K, VectorSearch

                vectors = VectorSearch.load(conn)
                forms = list(dict.fromkeys(forms))
                vector_note = (
                    f"`{vectors.embedder.name}`, {len(vectors.index.matrix)} chunks, top {VECTOR_TOP_K} files per question; "
                    f"question form {forms[0]}" + (f" (also run: {', '.join(forms[1:])})" if forms[1:] else "")
                )
            runs = evaluate(
                conn, half, config, shares, segmenters, fusions, vectors, forms if args.vector else None,
                [(name, other) for name, other, _ in others], ablate=args.ablate, graph=graph,
            )
        except (ImportError, RuntimeError, ValueError) as error:  # a missing dependency or vectors; a weights file that does not fit
            out.write(f"{error}\n")
            return 2
    sources = {
        "labels": _shown_path(args.file),
        "split": _shown_path(args.split),
        "db": _shown_path(args.db),
        "config": _shown_path(args.config),
        "files": str(n_files),
        "outside": str(len(outside)) if outside else "",
        "subset": subset,
        "vectors": vector_note,
        "graph": graph_note,
        "others": "; ".join(
            f"`{name}` = `{_shown_path(path)}` (digest `{other.digest}`, unit_share {other.params['unit_share']:g}, "
            f"vector {'on' if other.vector else 'off'}" + (", graph on" if other.graph else "") + ")"
            for name, other, path in others
        ),
    }
    out.write(
        render_report(runs, half, half=args.half, split=split, config=config, sources=sources, detail=args.detail, pairs=pairs)
    )
    return 0


WEIGHTS_NAME = re.compile(r"^[a-z0-9][a-z0-9-]*$")


def _other_weights(specs: Sequence[str]):
    """``["searched=path.json"]`` -> [(name, config, path)]."""
    others = []
    for spec in specs:
        name, eq, path = spec.partition("=")
        if not eq or not WEIGHTS_NAME.match(name):
            raise ValueError(f"--weights {spec!r}: give NAME=PATH, the name in lower-case letters, digits and hyphens")
        if not Path(path).exists():
            raise ValueError(f"--weights {spec!r}: no weights file at {path}")
        others.append((name, load_config(path), path))
    if len({name for name, _, _ in others}) != len(others):
        raise ValueError("--weights: each name once")
    return others


def _cmd_tune(args: argparse.Namespace, out: TextIO) -> int:
    for path, what in ((args.db, "index"), (args.config, "weights file"), (args.split, "split file")):
        if not Path(path).exists():
            out.write(f"no {what} at {path}\n")
            return 2
    questions = _load_or_report(args.file, out)
    if questions is None:
        return 1
    split = load_split(args.split)
    try:
        check_split(split, questions)
    except SplitError as error:
        out.write(f"{error}\n")
        return 1
    try:
        from . import tune
    except ImportError as error:  # numpy
        out.write(f'the weight search needs numpy: pip install -e ".[tune]" ({error})\n')
        return 2
    base_raw = json.loads(Path(args.config).read_text(encoding="utf-8"))
    config = load_config(args.config)
    try:
        seeds = tune.parse_seeds(args.seeds)
        bars = [tune.parse_bar(spec, args.paths) for spec in args.bar]
        settings = tune.SearchSettings(args.random, args.population, args.generations, tuple(sorted(config.profiles)))
        if min(args.random, args.population, args.generations) < 1 or args.population > args.random:
            raise ValueError("--random, --population and --generations must be positive, with --population at most --random")
        if config.params["unit_share"] not in UNIT_SHARE_GRID:
            raise ValueError(f"the base weights' unit_share {config.params['unit_share']:g} is not on the grid {UNIT_SHARE_GRID}")
    except ValueError as error:
        out.write(f"{error}\n")
        return 2
    chosen_ids = set(split.halves["tuning"])  # the search never sees the held-out half
    half = [q for q in questions if q.qid in chosen_ids]
    try:
        folds = tune.make_folds(half, args.folds, args.fold_seed, split.together)
    except ValueError as error:
        out.write(f"{error}\n")
        return 2
    out_prefix = Path(args.out)
    targets = [Path(f"{out_prefix}-best.json")] + [Path(f"{out_prefix}-seed{seed}.json") for seed in seeds]
    existing = [str(t) for t in targets if t.exists()]
    if existing:
        out.write(f"refusing to overwrite {', '.join(existing)}: a search's output is written once\n")
        return 2
    vector_note = ""
    with connect(args.db) as conn:
        vectors = None
        if args.paths == "vector":
            try:
                from .vector import VectorSearch

                vectors = VectorSearch.load(conn)
            except (ImportError, RuntimeError) as error:
                out.write(f"{error}\n")
                return 2
            vector_note = f"`{vectors.embedder.name}`, question form {config.vector_query}"
        cands = tune.collect(conn, half, config, vectors, bars=bars)
    configured_block = cands.blocks[("literal", config.params["unit_share"])]
    configured = tune.score_questions(configured_block, tune.config_weights(config), half, range(len(half)))
    chosen, runs = tune.search(cands, args.paths, seeds, settings)
    fold_results = tune.cross_validate(cands, args.paths, folds, seeds, settings)

    out_prefix.parent.mkdir(parents=True, exist_ok=True)
    written = {}
    for run in runs:
        note = (
            f"Written by `bodycraft tune` from {_shown_path(args.config)}: the best setting of seed {run.seed} "
            f"on the tuning half of {_shown_path(args.split)} (labels digest {split.labels_digest}), "
            f"{args.paths} paths, mean NDCG@10 {run.fitness:.3f} there. Not a hand-set value."
        )
        raw = tune.weights_file(base_raw, run.best, args.paths, cands.shares, note)
        for target in [Path(f"{out_prefix}-seed{run.seed}.json")] + ([targets[0]] if run is chosen else []):
            with open(target, "x", encoding="utf-8") as handle:
                json.dump(raw, handle, ensure_ascii=False, indent=2)
                handle.write("\n")
        written[run.seed] = _shown_path(f"{out_prefix}-seed{run.seed}.json")
    sources = {
        "labels": _shown_path(args.file),
        "digest": split.labels_digest,
        "split": _shown_path(args.split),
        "db": _shown_path(args.db),
        "config": _shown_path(args.config),
        "base_digest": config.digest,
        "segmenter": config.segmenter,
        "vectors": vector_note,
        "fold_seed": str(args.fold_seed),
    }
    out.write(
        tune.render_report(
            path_set=args.paths, cands=cands, configured=configured, chosen=chosen, runs=runs,
            folds=fold_results, settings=settings, sources=sources, written=written,
        )
        + f"\nChosen: seed {chosen.seed}, written to `{_shown_path(str(targets[0]))}`.\n"
    )
    return 0


def build_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(prog="bodycraft", description=__doc__.split("\n\n")[0])
    sub = parser.add_subparsers(dest="command", required=True)

    index = sub.add_parser("index", help="index every Markdown file under a folder")
    index.add_argument("corpus", help="corpus root folder")
    index.add_argument("--db", default="index.db", help="index file (default: index.db)")
    index.add_argument("--max-chunk-chars", type=int, default=DEFAULT_MAX_CHUNK_CHARS)

    embed = sub.add_parser("embed", help="embed every chunk for the vector path (needs the optional dependencies)")
    embed.add_argument("--db", default="index.db", help="index file (default: index.db)")
    embed.add_argument(
        "--model",
        default="BAAI/bge-small-zh-v1.5",
        help="sentence-transformers model, or `hash` for a lexical stand-in that needs no model (default: %(default)s)",
    )
    embed.add_argument("--revision", help="model revision to pin; the default model has one built in")
    embed.add_argument("--device", default="cpu", help="cpu (default, reproducible) or e.g. mps")
    embed.add_argument("--batch-size", type=int, default=64)
    embed.add_argument("--replace", action="store_true", help="replace vectors made by another embedder")
    embed.add_argument("--progress", action="store_true", help="show progress")

    gr = sub.add_parser("graph", help="build the entity graph for the graph path from the corpus's glossary")
    gr.add_argument("corpus", help="the corpus root folder the index was built from")
    gr.add_argument("--db", default="index.db", help="index file (default: index.db)")
    gr.add_argument(
        "--glossary", default="reference/glossary", help="glossary folder under the corpus root (default: %(default)s)"
    )

    search = sub.add_parser("search", help="search the index; no query reads queries from stdin")
    search.add_argument("query", nargs="?", help="the question; omit for one query per input line")
    search.add_argument("--db", default="index.db", help="index file (default: index.db)")
    search.add_argument("--config", default=str(DEFAULT_CONFIG), help="weights file")
    search.add_argument("--top", type=int, default=10, help="results to show (default: 10)")
    search.add_argument("--no-log", action="store_true", help="do not write this search to search_log")
    search.add_argument("--json", action="store_true", help="one JSON object per query")

    labels = sub.add_parser("labels", help="check a label file, and its paths against an index")
    labels.add_argument("file", help="label file, e.g. eval/k8s-zh/questions.md")
    labels.add_argument("--db", help="index to check the labelled paths against")

    split = sub.add_parser("split", help="split the confirmed questions into tuning and held-out halves, once")
    split.add_argument("file", help="label file")
    split.add_argument("--out", required=True, help="split file to create; an existing file is never replaced")
    split.add_argument("--seed", type=int, required=True, help="drawn once, before any evaluation")
    split.add_argument(
        "--extend",
        metavar="SPLIT",
        help="keep every question of this earlier split in its half and deal only the questions confirmed since",
    )
    split.add_argument(
        "--together",
        action="append",
        default=[],
        metavar="ID,ID",
        help="questions asking the same thing in other words; kept in one half (repeatable)",
    )
    split.add_argument(
        "--into",
        choices=HALVES,
        help="with --extend: put every new question in this half, e.g. a batch written as a fresh test set",
    )

    ev = sub.add_parser("eval", help="compare ranking systems on one half of a labelled question set")
    ev.add_argument("file", help="label file")
    ev.add_argument("--split", required=True, help="split file made by `bodycraft split`")
    ev.add_argument("--half", choices=HALVES, default="tuning", help="which half to run (default: tuning)")
    ev.add_argument("--db", default="index.db", help="index file (default: index.db)")
    ev.add_argument("--config", default=str(DEFAULT_CONFIG), help="weights file")
    ev.add_argument(
        "--unit-share",
        default=",".join(f"{v:g}" for v in UNIT_SHARE_GRID),
        help="comma-separated values to try; the configured value is always included",
    )
    ev.add_argument(
        "--segmenter",
        help="comma-separated query segmenters to compare (bigram, jieba); the configured one is always included",
    )
    ev.add_argument(
        "--rrf-paths",
        action="append",
        default=[],
        metavar="PATHS",
        help="also run rank fusion over only these paths, e.g. section,fts; `all` runs every subset (repeatable)",
    )
    ev.add_argument(
        "--only-new",
        action="store_true",
        help="score only the questions this split added to the split it extends",
    )
    ev.add_argument("--vector", action="store_true", help="add the vector systems; needs `bodycraft embed` first")
    ev.add_argument("--graph", action="store_true", help="add the graph systems; needs `bodycraft graph` first")
    ev.add_argument(
        "--vector-query",
        metavar="FORMS",
        help="other question forms to run the vector path with (instruction, plain); the configured one is always run",
    )
    ev.add_argument(
        "--pair",
        action="append",
        default=[],
        metavar="FIRST,SECOND",
        help="also compare two systems head to head, e.g. vector:plain,vector or rrf:section+fts@1,weights@0.5 (repeatable)",
    )
    ev.add_argument(
        "--weights",
        action="append",
        default=[],
        metavar="NAME=PATH",
        help="also score with another weights file, as system weights:NAME (repeatable)",
    )
    ev.add_argument(
        "--ablate",
        action="store_true",
        help="also switch each path and each profile of the configured weights off in turn, at the configured unit_share",
    )
    ev.add_argument("--detail", action="store_true", help="add the rank of the first relevant page per question")

    tn = sub.add_parser("tune", help="search the profiles' weights on the tuning half (needs numpy)")
    tn.add_argument("file", help="label file")
    tn.add_argument("--split", required=True, help="split file made by `bodycraft split`")
    tn.add_argument("--db", default="index.db", help="index file (default: index.db)")
    tn.add_argument("--config", default=str(DEFAULT_CONFIG), help="base weights file (segmenter, question form)")
    tn.add_argument("--paths", choices=("literal", "vector"), default="literal", help="paths whose weights are searched")
    tn.add_argument("--seeds", default="1,2,3,4,5", help="independent runs (default: 1,2,3,4,5)")
    tn.add_argument("--random", type=int, default=400, help="random settings per seed (default: 400)")
    tn.add_argument("--population", type=int, default=40, help="genetic algorithm population (default: 40)")
    tn.add_argument("--generations", type=int, default=40, help="genetic algorithm generations (default: 40)")
    tn.add_argument("--folds", type=int, default=5, help="cross-validation folds (default: 5)")
    tn.add_argument("--fold-seed", type=int, default=1, help="seed for dealing the folds (default: 1)")
    tn.add_argument(
        "--bar", action="append", default=[], metavar="PATHS@SHARE",
        help="a rank fusion to compare the out-of-fold weights with, e.g. section,fts@1 (repeatable)",
    )
    tn.add_argument("--out", required=True, help="prefix for the weights files written: PREFIX-best.json, PREFIX-seedN.json")
    return parser


def main(argv: Optional[List[str]] = None, out: TextIO = sys.stdout, stdin: TextIO = sys.stdin) -> int:
    args = build_parser().parse_args(argv)
    if args.command == "index":
        return _cmd_index(args, out)
    if args.command == "embed":
        return _cmd_embed(args, out)
    if args.command == "graph":
        return _cmd_graph(args, out)
    if args.command == "labels":
        return _cmd_labels(args, out)
    if args.command == "split":
        return _cmd_split(args, out)
    if args.command == "eval":
        return _cmd_eval(args, out)
    if args.command == "tune":
        return _cmd_tune(args, out)
    return _cmd_search(args, out, stdin)
