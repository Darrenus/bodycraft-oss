"""SQLite schema for the corpus index.

One file holds everything: chunk text and its FTS5 mirror, the section index, the
entity tables that back the graph path, and the search log that later becomes the
evaluation set.

The search log deliberately stores *features only* — file ids, per-path match
rates, scores, which paths hit — and never chunk text or model output. A row is a
couple of kilobytes, so logging every search stays cheap, and the log can be shared
or committed without carrying corpus content with it.
"""

from __future__ import annotations

import sqlite3
from pathlib import Path

SCHEMA = """
PRAGMA journal_mode = WAL;
PRAGMA foreign_keys = ON;

-- One row per source document.
CREATE TABLE IF NOT EXISTS files (
    file_id     INTEGER PRIMARY KEY,
    rel_path    TEXT NOT NULL UNIQUE,   -- path relative to the corpus root
    file_name   TEXT NOT NULL,          -- basename, scored separately from the path
    doc_type    TEXT,                   -- corpus-specific classification, nullable
    n_chunks    INTEGER NOT NULL DEFAULT 0,
    indexed_at  TEXT NOT NULL
);
CREATE INDEX IF NOT EXISTS idx_files_name ON files(file_name);

-- Contiguous text spans. `ordinal` preserves document order.
CREATE TABLE IF NOT EXISTS file_chunks (
    chunk_id    INTEGER PRIMARY KEY,
    file_id     INTEGER NOT NULL REFERENCES files(file_id) ON DELETE CASCADE,
    ordinal     INTEGER NOT NULL,
    section_id  INTEGER REFERENCES section_index(section_id) ON DELETE SET NULL,
    chunk_text  TEXT NOT NULL,
    UNIQUE (file_id, ordinal)
);
CREATE INDEX IF NOT EXISTS idx_chunks_file ON file_chunks(file_id);

-- FTS5 mirror of chunk_text. External-content keeps one copy of the text.
CREATE VIRTUAL TABLE IF NOT EXISTS chunk_fts USING fts5(
    chunk_text,
    content = 'file_chunks',
    content_rowid = 'chunk_id',
    tokenize = 'unicode61'
);
CREATE TRIGGER IF NOT EXISTS chunk_fts_ai AFTER INSERT ON file_chunks BEGIN
    INSERT INTO chunk_fts(rowid, chunk_text) VALUES (new.chunk_id, new.chunk_text);
END;
CREATE TRIGGER IF NOT EXISTS chunk_fts_ad AFTER DELETE ON file_chunks BEGIN
    INSERT INTO chunk_fts(chunk_fts, rowid, chunk_text) VALUES ('delete', old.chunk_id, old.chunk_text);
END;
CREATE TRIGGER IF NOT EXISTS chunk_fts_au AFTER UPDATE ON file_chunks BEGIN
    INSERT INTO chunk_fts(chunk_fts, rowid, chunk_text) VALUES ('delete', old.chunk_id, old.chunk_text);
    INSERT INTO chunk_fts(rowid, chunk_text) VALUES (new.chunk_id, new.chunk_text);
END;

-- Heading hierarchy. `depth` lets generic headings ("Overview") be down-weighted.
CREATE TABLE IF NOT EXISTS section_index (
    section_id     INTEGER PRIMARY KEY,
    file_id        INTEGER NOT NULL REFERENCES files(file_id) ON DELETE CASCADE,
    section_title  TEXT NOT NULL,
    section_number TEXT,
    depth          INTEGER NOT NULL DEFAULT 1,
    ordinal        INTEGER NOT NULL
);
CREATE INDEX IF NOT EXISTS idx_sections_file ON section_index(file_id);
CREATE INDEX IF NOT EXISTS idx_sections_title ON section_index(section_title);

-- Entities, and the two tables that make the graph path possible.
CREATE TABLE IF NOT EXISTS entities (
    entity_id   INTEGER PRIMARY KEY,
    surface     TEXT NOT NULL,
    entity_type TEXT,
    UNIQUE (surface, entity_type)
);
CREATE TABLE IF NOT EXISTS file_entities (
    file_id    INTEGER NOT NULL REFERENCES files(file_id) ON DELETE CASCADE,
    entity_id  INTEGER NOT NULL REFERENCES entities(entity_id) ON DELETE CASCADE,
    weight     REAL NOT NULL DEFAULT 1.0,
    PRIMARY KEY (file_id, entity_id)
);
CREATE INDEX IF NOT EXISTS idx_file_entities_entity ON file_entities(entity_id);

-- Features of one search. No chunk text, no model output: a row stays small enough
-- that logging every search is free, and the log carries no corpus content.
CREATE TABLE IF NOT EXISTS search_log (
    search_id     INTEGER PRIMARY KEY,
    query         TEXT NOT NULL,
    created_at    TEXT NOT NULL,
    config_digest TEXT NOT NULL,   -- hash of the weight config that produced this ranking
    results_json  TEXT NOT NULL,   -- [{file_id, score, match_rates, hit_paths, winner}]
    selected_json TEXT,            -- file ids judged relevant, if a judgement exists
    label_source  TEXT             -- 'human' | 'model-selection' | NULL; never inferred
);
CREATE INDEX IF NOT EXISTS idx_search_log_query ON search_log(query);
"""


def connect(db_path: str | Path) -> sqlite3.Connection:
    """Open the index, creating the schema if it does not exist yet."""
    path = Path(db_path)
    path.parent.mkdir(parents=True, exist_ok=True)
    conn = sqlite3.connect(path)
    conn.row_factory = sqlite3.Row
    conn.executescript(SCHEMA)
    return conn


def table_names(conn: sqlite3.Connection) -> set[str]:
    """Every table and virtual table in the database."""
    rows = conn.execute("SELECT name FROM sqlite_master WHERE type = 'table'").fetchall()
    return {row["name"] for row in rows}
