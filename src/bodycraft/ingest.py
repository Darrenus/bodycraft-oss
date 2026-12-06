"""Turn a folder of Markdown files into the index.

For each file, ``ingest_corpus``:

- drops YAML front matter, keeping its ``title`` as the document's top section, and
  drops HTML comments (translated docs often keep the source text in them, which
  would otherwise be indexed as if it were content);
- reduces Markdown links to their text, so URLs do not flood the full-text index,
  and replaces Hugo shortcodes (``{{< ... >}}``, ``{{% ... %}}``, common on
  documentation sites) with the text they display, or with nothing;
- records every ATX heading (``#`` to ``######``) outside fenced code blocks as a
  section. ``depth`` is the heading level, 0 for the front-matter title, and a
  leading number such as ``3.2`` is split into ``section_number``;
- splits each section's body into chunks of at most ``max_chunk_chars`` characters,
  breaking at blank lines first, then after sentence-ending punctuation, then hard;
- writes files, sections and chunks in one transaction. The full-text mirror follows
  through the triggers in ``schema.py``.

Re-running is idempotent. A file that is already indexed keeps its ``file_id`` and has
its sections and chunks replaced, so ids stored in the search log stay valid across
re-indexing; files that are no longer in the corpus are removed.
"""

from __future__ import annotations

import re
import sqlite3
from dataclasses import dataclass, field
from datetime import datetime, timezone
from pathlib import Path
from typing import Iterable, List, Optional, Tuple

DEFAULT_MAX_CHUNK_CHARS = 600
DEFAULT_PATTERNS = ("*.md", "*.markdown")

_HEADING = re.compile(r"^(#{1,6})\s+(.*?)\s*#*\s*$")
_ANCHOR = re.compile(r"\s*\{#[^}]*\}\s*$")  # trailing "{#some-id}", Hugo/Pandoc style
# "3", "3.2", "3.2.1", optionally followed by a dot. At most three digits per part,
# so a year at the start of a heading ("2024 年变更") is not taken as a number.
_SECTION_NUMBER = re.compile(r"^(\d{1,3}(?:\.\d{1,3})*)\.?\s+(\S.*)$")
_FENCE = re.compile(r"^\s*(```+|~~~+)")
_COMMENT = re.compile(r"<!--.*?-->", re.DOTALL)
_LINK = re.compile(r"!?\[([^\]\n]*)\]\([^)\n]*\)")
_PARAGRAPH_BREAK = re.compile(r"\n\s*\n")
_SHORTCODE = re.compile(r"\{\{[<%](.*?)[%>]\}\}", re.DOTALL)
_SHORTCODE_TEXT = re.compile(r'\btext="([^"]*)"')
_SHORTCODE_TERM = re.compile(r'\bterm_id="([^"]*)"')
_SHORTCODE_HEADING = re.compile(r'^heading\s+"([^"]+)"$')
# What the `heading` shortcode displays, from the Kubernetes site's zh-cn translation
# file. An unknown key is shown as the key itself.
HEADING_LABELS = {
    "cleanup": "清理现场",
    "envvars": "环境变量",
    "examples": "示例",
    "objectives": "教程目标",
    "options": "选项",
    "parentoptions": "继承于父命令的选项",
    "prerequisites": "准备开始",
    "seealso": "另请参见",
    "synopsis": "简介",
    "whatsnext": "接下来",
}
_SENTENCE_END = re.compile(r"(?<=[。！？；!?;])")


@dataclass
class Section:
    title: Optional[str]  # None for text before the first heading in a file without a title
    number: Optional[str]
    depth: int
    lines: List[str] = field(default_factory=list)

    @property
    def body(self) -> str:
        return "\n".join(self.lines).strip()


@dataclass
class IngestStats:
    files: int = 0
    sections: int = 0
    chunks: int = 0
    removed: int = 0


def split_front_matter(text: str) -> Tuple[Optional[str], str]:
    """Return ``(title, rest)``. Only the ``title`` key is read; YAML is not parsed."""
    if not text.startswith("---\n"):
        return None, text
    end = re.search(r"^(?:---|\.\.\.)\s*$", text[4:], re.MULTILINE)
    if end is None:
        return None, text
    header = text[4 : 4 + end.start()]
    rest = text[4 + end.end() :]
    title = None
    for line in header.splitlines():
        key, sep, value = line.partition(":")
        if sep and key.strip() == "title":
            title = value.strip().strip("'\"") or None
            break
    return title, rest


def _render_shortcode(match: "re.Match[str]") -> str:
    inner = " ".join(match.group(1).split())
    heading = _SHORTCODE_HEADING.match(inner)
    if heading:
        return HEADING_LABELS.get(heading.group(1), heading.group(1))
    text = _SHORTCODE_TEXT.search(inner)
    if text:  # e.g. glossary_tooltip text="Pod" term_id="pod"
        return text.group(1)
    if inner.startswith("glossary_tooltip"):
        term = _SHORTCODE_TERM.search(inner)
        return term.group(1) if term else ""
    return ""  # layout tags (note, tabs, include, ref, ...): keep what they wrap, drop the tag


def clean_markup(text: str) -> str:
    """Drop HTML comments, reduce links to their text and render Hugo shortcodes."""
    text = _COMMENT.sub("", text)
    text = _SHORTCODE.sub(_render_shortcode, text)
    return _LINK.sub(r"\1", text)


def _split_heading(raw: str) -> Tuple[Optional[str], str]:
    title = _ANCHOR.sub("", raw).strip()
    match = _SECTION_NUMBER.match(title)
    if match:
        return match.group(1), match.group(2).strip()
    return None, title


def parse_markdown(text: str) -> List[Section]:
    """Split a Markdown document into sections, in document order."""
    text = text.replace("\r\n", "\n").replace("\r", "\n")
    title, text = split_front_matter(text)
    text = clean_markup(text)

    sections = [Section(title=title, number=None, depth=0)]
    fence: Optional[str] = None
    for line in text.split("\n"):
        opening = _FENCE.match(line)
        if fence is not None:
            # A fence closes only with the same character, at least as long.
            if opening and opening.group(1)[0] == fence[0] and len(opening.group(1)) >= len(fence):
                fence = None
            sections[-1].lines.append(line)
            continue
        if opening:
            fence = opening.group(1)
            sections[-1].lines.append(line)
            continue
        heading = _HEADING.match(line)
        if heading and heading.group(2).strip():
            number, heading_title = _split_heading(heading.group(2))
            if heading_title:
                sections.append(Section(heading_title, number, len(heading.group(1))))
                continue
        sections[-1].lines.append(line)

    # Keep the leading section only if it has a title or some text.
    if sections[0].title is None and not sections[0].body:
        sections.pop(0)
    return sections


def _split_long(text: str, max_chars: int) -> List[str]:
    """Break one paragraph into pieces of at most ``max_chars``, at sentence ends if possible."""
    if len(text) <= max_chars:
        return [text]
    pieces: List[str] = []
    current = ""
    for sentence in (s for s in _SENTENCE_END.split(text) if s):
        while len(sentence) > max_chars:  # no sentence end in sight: cut hard
            if current:
                pieces.append(current)
                current = ""
            pieces.append(sentence[:max_chars])
            sentence = sentence[max_chars:]
        if len(current) + len(sentence) > max_chars:
            pieces.append(current)
            current = sentence
        else:
            current += sentence
    if current:
        pieces.append(current)
    return [piece.strip() for piece in pieces if piece.strip()]


def chunk_text(body: str, max_chars: int = DEFAULT_MAX_CHUNK_CHARS) -> List[str]:
    """Pack paragraphs into chunks of at most ``max_chars`` characters."""
    if max_chars < 1:
        raise ValueError("max_chars must be positive")
    chunks: List[str] = []
    current = ""
    for paragraph in _PARAGRAPH_BREAK.split(body):
        paragraph = paragraph.strip()
        if not paragraph:
            continue
        for piece in _split_long(paragraph, max_chars):
            if current and len(current) + 2 + len(piece) > max_chars:
                chunks.append(current)
                current = piece
            else:
                current = f"{current}\n\n{piece}" if current else piece
    if current:
        chunks.append(current)
    return chunks


def _corpus_files(root: Path, patterns: Iterable[str]) -> List[Path]:
    found = set()
    for pattern in patterns:
        for path in root.rglob(pattern):
            parts = path.relative_to(root).parts
            if path.is_file() and not any(part.startswith(".") for part in parts):
                found.add(path)
    return sorted(found, key=lambda p: p.relative_to(root).as_posix())


def _index_file(
    conn: sqlite3.Connection, rel_path: str, file_name: str, text: str, now: str, max_chars: int
) -> Tuple[int, int]:
    row = conn.execute("SELECT file_id FROM files WHERE rel_path = ?", (rel_path,)).fetchone()
    if row is None:
        file_id = conn.execute(
            "INSERT INTO files (rel_path, file_name, indexed_at) VALUES (?, ?, ?)",
            (rel_path, file_name, now),
        ).lastrowid
    else:
        file_id = row[0]
        # Chunks first: their section_id points at the sections.
        conn.execute("DELETE FROM file_chunks WHERE file_id = ?", (file_id,))
        conn.execute("DELETE FROM section_index WHERE file_id = ?", (file_id,))
        conn.execute("UPDATE files SET file_name = ?, indexed_at = ? WHERE file_id = ?", (file_name, now, file_id))

    n_sections = 0
    chunk_ordinal = 0
    for section_ordinal, section in enumerate(parse_markdown(text)):
        section_id = None
        if section.title is not None:
            section_id = conn.execute(
                "INSERT INTO section_index (file_id, section_title, section_number, depth, ordinal) "
                "VALUES (?, ?, ?, ?, ?)",
                (file_id, section.title, section.number, section.depth, section_ordinal),
            ).lastrowid
            n_sections += 1
        for chunk in chunk_text(section.body, max_chars):
            conn.execute(
                "INSERT INTO file_chunks (file_id, ordinal, section_id, chunk_text) VALUES (?, ?, ?, ?)",
                (file_id, chunk_ordinal, section_id, chunk),
            )
            chunk_ordinal += 1
    conn.execute("UPDATE files SET n_chunks = ? WHERE file_id = ?", (chunk_ordinal, file_id))
    return n_sections, chunk_ordinal


def ingest_corpus(
    conn: sqlite3.Connection,
    root: str | Path,
    *,
    patterns: Iterable[str] = DEFAULT_PATTERNS,
    max_chunk_chars: int = DEFAULT_MAX_CHUNK_CHARS,
) -> IngestStats:
    """Index every Markdown file under ``root``. See the module docstring."""
    root = Path(root)
    if not root.is_dir():
        raise NotADirectoryError(f"corpus root {root} is not a directory")
    now = datetime.now(timezone.utc).isoformat(timespec="seconds")
    stats = IngestStats()
    seen = set()
    with conn:  # one transaction: a failure leaves the previous index intact
        for path in _corpus_files(root, patterns):
            rel_path = path.relative_to(root).as_posix()
            seen.add(rel_path)
            text = path.read_text(encoding="utf-8", errors="replace")
            n_sections, n_chunks = _index_file(conn, rel_path, path.name, text, now, max_chunk_chars)
            stats.files += 1
            stats.sections += n_sections
            stats.chunks += n_chunks
        for row in conn.execute("SELECT file_id, rel_path FROM files").fetchall():
            if row[1] not in seen:
                conn.execute("DELETE FROM file_chunks WHERE file_id = ?", (row[0],))
                conn.execute("DELETE FROM files WHERE file_id = ?", (row[0],))
                stats.removed += 1
    return stats
