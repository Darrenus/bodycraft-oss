"""The graph path: the corpus's own glossary as entities, and the pages linked to them.

The design this re-implements found the entities a question names and scored files by
their direct entity hits; expanding along relations between entities was taken out of
the ranking. This path does the same on public data, with entities nobody here chose.

**Entities.** The Kubernetes documentation keeps a glossary, one Markdown page per term
under ``reference/glossary``, each with an ``id``, a ``title`` such as
``持久卷（Persistent Volume）``, optional ``aka`` aliases and a ``full_link`` to the page that
explains the term. Each entry (a page with an ``id``) is an entity. Pages tag the terms
they use with shortcodes, ``{{< glossary_tooltip text="Pod" term_id="pod" >}}`` and
``glossary_definition``: the authors' own links from a page to an entity. A tag names
an entry by its file name, ignoring case: some entries carry an ``id`` that differs from
their file name (``storage-class.md`` has ``id: storageclass``), and the tags use the file
name.

**Names.** An entity's names are the parts of its title and aliases, split at brackets
(full or half width) and semicolons, plus its file name, plus, for an English name of two or more
capitalised words, the words run together (``Persistent Volume`` -> ``PersistentVolume``,
the spelling of the API). Runs of white space count as one space. Names shorter than two
characters are dropped.

**Links.** A file is linked to an entity

- at ``ABOUT`` (1.0) if it is the page the entry's ``full_link`` points to (one entry
  spells the key ``full-link``; both are read). A site link resolves to the indexed file
  at that address, or else to the page that declares the address among its ``aliases``,
  which is how the site keeps a moved page's old address working;
- at ``MENTION`` (0.5) if it tags the term outside HTML comments (the Chinese pages keep
  the English original in comments, tags included), or if it is the entry's own page.

The stronger link counts. A tag naming a term the glossary does not have is skipped and
reported.

**A question's entities** are found by reading it left to right and taking, at each
position, the longest name that starts there, ignoring case. A name that begins or ends
with an ASCII letter or digit must not run on into one (``Pod`` is not found inside
``PodSecurity``).

**Rate.** Each entity found is weighted by its rarity, with the smoothed inverse document
frequency the literal paths give their terms, a file counting if it is linked to the
entity at all; an entity linked to no file gets no weight. A file's rate is the weighted
share of the question's entities it is linked to, each at the strength of its link:

    rate(file) = sum over entities e of w(e) * link(file, e) / sum of w(e)

so a file that is the home page of every entity the question names scores 1.

**Not built:** expansion along relations between entities. The glossary entries tag one
another, so the relations are there to be read; the design this follows moved that step
out of the ranking.

``build_graph`` reads the corpus again, so it refuses a folder whose Markdown files are
not the ones the index holds, and it replaces whatever graph the index had. A graph built
before the index changed is refused at load. Nothing here needs a model or a network.
"""

from __future__ import annotations

import hashlib
import json
import math
import re
import sqlite3
from collections import defaultdict
from dataclasses import dataclass, field
from pathlib import Path, PurePosixPath
from typing import Dict, Iterable, List, Mapping, Optional, Sequence, Set, Tuple

from .ingest import DEFAULT_PATTERNS, _COMMENT, _SHORTCODE, _SHORTCODE_TERM, _corpus_files
from .retrieve import idf

ABOUT = 1.0
MENTION = 0.5
GLOSSARY_DIR = "reference/glossary"
ENTITY_TYPE = "glossary"
MIN_NAME_CHARS = 2

_BRACKETS = re.compile(r"[（）()]")
_SEPARATORS = re.compile(r"[；;]")
_CAPITALISED = re.compile(r"^[A-Z][A-Za-z0-9]*$")
_INLINE_LIST = re.compile(r"^\[(.*)\]$")


def _ascii_word(char: str) -> bool:
    return char.isascii() and char.isalnum()


def _front_matter(text: str) -> Optional[Dict[str, object]]:
    """The scalar and list keys of a YAML front matter block; enough for glossary entries."""
    if not text.startswith("---\n"):
        return None
    end = re.search(r"^(?:---|\.\.\.)\s*$", text[4:], re.MULTILINE)
    if end is None:
        return None
    fields: Dict[str, object] = {}
    key: Optional[str] = None
    for line in text[4 : 4 + end.start()].splitlines():
        top = re.match(r"^([A-Za-z_][\w-]*):\s*(.*?)\s*$", line)
        if top:
            key, value = top.group(1), top.group(2)
            inline = _INLINE_LIST.match(value)
            if inline:
                fields[key] = [part.strip().strip("'\"") for part in inline.group(1).split(",") if part.strip()]
            else:
                fields[key] = value.strip("'\"")
            continue
        item = re.match(r"^\s*-\s+(.*?)\s*$", line)
        if item and key is not None:
            current = fields.get(key)
            items = current if isinstance(current, list) else []
            items.append(item.group(1).strip("'\""))
            fields[key] = items
    return fields


def entry_names(title: str, aliases: Sequence[str], term_id: str) -> Tuple[str, ...]:
    """An entity's names. See "Names" in the module docstring."""
    names: List[str] = []
    for text in [title, *aliases]:
        for part in _BRACKETS.split(text):
            for name in _SEPARATORS.split(part):
                name = " ".join(name.split())
                if name:
                    names.append(name)
    names.append(term_id)
    for name in list(names):
        words = name.split()
        if len(words) >= 2 and all(_CAPITALISED.match(word) for word in words):
            names.append("".join(words))
    return tuple(name for name in dict.fromkeys(names) if len(name) >= MIN_NAME_CHARS)


def _site_key(link: str) -> Optional[str]:
    """``/zh-cn/docs/concepts/storage/volumes/#x`` -> ``concepts/storage/volumes``; None for other sites."""
    target = re.sub(r"[#?].*$", "", link or "").strip()
    if not target.startswith("/"):
        return None
    target = re.sub(r"^/(?:zh-cn/)?docs/", "", target).strip("/")
    return target or None


def page_aliases(texts: Mapping[str, str]) -> Dict[str, str]:
    """Site address -> the file that declares it among its front matter ``aliases``; the first file wins."""
    found: Dict[str, str] = {}
    for rel in sorted(texts):
        fields = _front_matter(texts[rel]) or {}
        aliases = fields.get("aliases")
        for alias in aliases if isinstance(aliases, list) else [aliases] if isinstance(aliases, str) else []:
            key = _site_key(alias)
            if key is not None:
                found.setdefault(key, rel)
    return found


def resolve_link(link: str, paths: Iterable[str], aliases: Optional[Mapping[str, str]] = None) -> Optional[str]:
    """The indexed file a site link such as ``/zh-cn/docs/concepts/storage/volumes/`` points to."""
    target = _site_key(link)
    if target is None:
        return None
    paths = set(paths)
    for candidate in (f"{target}.md", f"{target}/_index.md", f"{target}/index.md"):
        if candidate in paths:
            return candidate
    moved = (aliases or {}).get(target)
    return moved if moved in paths else None


@dataclass(frozen=True)
class GlossaryEntry:
    term_id: str  # the entry's file name without .md: what tags use
    names: Tuple[str, ...]
    rel_path: str  # the entry's own page
    home: Optional[str]  # the page its full_link points to, if the corpus has it


def parse_entry(
    text: str, rel_path: str, paths: Iterable[str], aliases: Optional[Mapping[str, str]] = None
) -> Optional[GlossaryEntry]:
    """A glossary entry, or None for a page without an ``id`` (the glossary's index page)."""
    fields = _front_matter(text)
    if not fields or not isinstance(fields.get("id"), str) or not fields["id"]:
        return None
    term_id = PurePosixPath(rel_path).stem
    title = fields.get("title")
    aka = fields.get("aka")
    names_also = aka if isinstance(aka, list) else ([aka] if isinstance(aka, str) and aka else [])
    link = fields.get("full_link", fields.get("full-link"))
    return GlossaryEntry(
        term_id=term_id,
        names=entry_names(title if isinstance(title, str) else "", names_also, term_id),
        rel_path=rel_path,
        home=resolve_link(link, paths, aliases) if isinstance(link, str) else None,
    )


def page_mentions(text: str) -> List[str]:
    """The term ids a page tags with a ``glossary_*`` shortcode outside HTML comments, in order."""
    found = []
    for match in _SHORTCODE.finditer(_COMMENT.sub("", text)):
        inner = " ".join(match.group(1).split())
        if inner.startswith("glossary_"):
            term = _SHORTCODE_TERM.search(inner)
            if term:
                found.append(term.group(1))
    return list(dict.fromkeys(found))


def _paths_digest(paths: Iterable[str]) -> str:
    return hashlib.sha256("\n".join(sorted(paths)).encode("utf-8")).hexdigest()[:16]


@dataclass
class GraphStats:
    entities: int = 0
    names: int = 0
    links: int = 0
    about: int = 0
    linked_files: int = 0
    homes_missing: int = 0  # entries whose full_link is outside the corpus or absent
    unknown_terms: List[str] = field(default_factory=list)  # tagged, but not in the glossary
    digest: str = ""


def build_graph(
    conn: sqlite3.Connection,
    root: str | Path,
    glossary_dir: str = GLOSSARY_DIR,
    patterns: Iterable[str] = DEFAULT_PATTERNS,
) -> GraphStats:
    """Read the glossary and every page's tags from the corpus at ``root``; replace the index's graph."""
    root = Path(root)
    if not root.is_dir():
        raise NotADirectoryError(f"corpus root {root} is not a directory")
    indexed = {rel: fid for fid, rel in conn.execute("SELECT file_id, rel_path FROM files")}
    files = {path.relative_to(root).as_posix(): path for path in _corpus_files(root, patterns)}
    if set(files) != set(indexed):
        missing, extra = len(set(indexed) - set(files)), len(set(files) - set(indexed))
        raise ValueError(
            f"{root} is not the corpus this index was built from: {missing} indexed files are not in it, "
            f"and {extra} of its files are not indexed"
        )
    texts = {rel: files[rel].read_text(encoding="utf-8", errors="replace") for rel in sorted(files)}
    prefix = glossary_dir.strip("/") + "/"
    moved = page_aliases(texts)
    entries: Dict[str, GlossaryEntry] = {}
    for rel, text in texts.items():
        if rel.startswith(prefix):
            entry = parse_entry(text, rel, indexed, moved)
            if entry is not None:
                key = entry.term_id.casefold()
                if key in entries:
                    raise ValueError(f"glossary name {entry.term_id!r} is used by {entries[key].rel_path} and {rel}")
                entries[key] = entry
    if not entries:
        raise ValueError(f"no glossary entries under {root / glossary_dir}")

    links: Dict[Tuple[str, str], float] = {}  # (rel_path, term_id) -> strength

    def link(rel: str, term_id: str, strength: float) -> None:
        links[(rel, term_id)] = max(links.get((rel, term_id), 0.0), strength)

    unknown: Set[str] = set()
    for rel, text in texts.items():
        for term in page_mentions(text):
            entry = entries.get(term.casefold())
            if entry is None:
                unknown.add(term)
            else:
                link(rel, entry.term_id, MENTION)
    for entry in entries.values():
        link(entry.rel_path, entry.term_id, MENTION)
        if entry.home is not None:
            link(entry.home, entry.term_id, ABOUT)

    ordered = sorted(entries.values(), key=lambda e: e.term_id)
    canonical = json.dumps(
        {"entities": [[e.term_id, list(e.names)] for e in ordered], "links": sorted([r, t, s] for (r, t), s in links.items())},
        ensure_ascii=False,
        separators=(",", ":"),
    )
    stats = GraphStats(
        entities=len(ordered),
        names=sum(len(e.names) for e in ordered),
        links=len(links),
        about=sum(1 for s in links.values() if s == ABOUT),
        linked_files=len({rel for rel, _ in links}),
        homes_missing=sum(1 for e in ordered if e.home is None),
        unknown_terms=sorted(unknown),
        digest=hashlib.sha256(canonical.encode("utf-8")).hexdigest()[:16],
    )
    with conn:  # one transaction: a failure leaves the previous graph in place
        conn.execute("DELETE FROM entities WHERE entity_type = ?", (ENTITY_TYPE,))  # cascades to names and links
        conn.execute("DELETE FROM graph_meta")
        ids = {}
        for entry in ordered:
            ids[entry.term_id] = conn.execute(
                "INSERT INTO entities (surface, entity_type) VALUES (?, ?)", (entry.term_id, ENTITY_TYPE)
            ).lastrowid
            conn.executemany(
                "INSERT INTO entity_names (entity_id, name) VALUES (?, ?)", [(ids[entry.term_id], n) for n in entry.names]
            )
        conn.executemany(
            "INSERT INTO file_entities (file_id, entity_id, weight) VALUES (?, ?, ?)",
            [(indexed[rel], ids[term], strength) for (rel, term), strength in sorted(links.items())],
        )
        conn.executemany(
            "INSERT INTO graph_meta (key, value) VALUES (?, ?)",
            [
                ("glossary", glossary_dir),
                ("digest", stats.digest),
                ("entities", str(stats.entities)),
                ("links", str(stats.links)),
                ("files", _paths_digest(indexed)),
            ],
        )
    return stats


@dataclass
class GraphIndex:
    """The graph as the path uses it: names to entities, entities to linked files."""

    names: Dict[str, Set[str]]  # casefolded name -> term ids
    links: Dict[str, Dict[int, float]]  # term id -> file id -> link strength
    n_files: int
    glossary: str
    digest: str
    longest: int = 0

    @classmethod
    def load(cls, conn: sqlite3.Connection) -> "GraphIndex":
        meta = dict(conn.execute("SELECT key, value FROM graph_meta").fetchall())
        if "digest" not in meta:
            raise RuntimeError("no entity graph in this index; run `bodycraft graph CORPUS_DIR --db ...` first")
        paths = [row[0] for row in conn.execute("SELECT rel_path FROM files")]
        if meta.get("files") != _paths_digest(paths):
            raise RuntimeError("the index has changed since its entity graph was built; run `bodycraft graph` again")
        names: Dict[str, Set[str]] = defaultdict(set)
        for name, term in conn.execute(
            "SELECT n.name, e.surface FROM entity_names n JOIN entities e USING (entity_id) WHERE e.entity_type = ?",
            (ENTITY_TYPE,),
        ):
            names[" ".join(name.split()).casefold()].add(term)
        links: Dict[str, Dict[int, float]] = defaultdict(dict)
        for term, file_id, weight in conn.execute(
            "SELECT e.surface, f.file_id, f.weight FROM file_entities f JOIN entities e USING (entity_id) "
            "WHERE e.entity_type = ?",
            (ENTITY_TYPE,),
        ):
            links[term][int(file_id)] = float(weight)
        return cls(
            names=dict(names),
            links=dict(links),
            n_files=len(paths),
            glossary=meta.get("glossary", ""),
            digest=meta["digest"],
            longest=max((len(n) for n in names), default=0),
        )

    def entities(self, question: str) -> List[str]:
        """The term ids named in ``question``, in order. See the module docstring."""
        text = " ".join(question.split()).casefold()
        found: List[str] = []
        i = 0
        while i < len(text):
            for length in range(min(self.longest, len(text) - i), MIN_NAME_CHARS - 1, -1):
                end = i + length
                terms = self.names.get(text[i:end])
                if not terms:
                    continue
                if _ascii_word(text[i]) and i > 0 and _ascii_word(text[i - 1]):
                    continue
                if _ascii_word(text[end - 1]) and end < len(text) and _ascii_word(text[end]):
                    continue
                found.extend(sorted(terms))
                i = end
                break
            else:
                i += 1
        return list(dict.fromkeys(found))

    def rates(self, question: str) -> Dict[int, float]:
        """file id -> rate, for the files linked to an entity the question names."""
        terms = [t for t in self.entities(question) if self.links.get(t)]
        if not terms:
            return {}
        weights = {t: idf(self.n_files, len(self.links[t])) for t in terms}
        total = math.fsum(weights.values())
        parts: Dict[int, List[float]] = defaultdict(list)
        for term in terms:
            for file_id, strength in self.links[term].items():
                parts[file_id].append(weights[term] * strength)
        return {file_id: min(1.0, math.fsum(p) / total) for file_id, p in parts.items()}

    def describe(self) -> str:
        n_links = sum(len(files) for files in self.links.values())
        return f"{len(self.links)} linked entities, {n_links} links, glossary `{self.glossary}`, digest `{self.digest}`"
