import sqlite3

import pytest

from bodycraft.schema import connect, table_names


@pytest.fixture()
def conn(tmp_path):
    with connect(tmp_path / "index.db") as c:
        yield c


def test_every_table_is_created(conn):
    names = table_names(conn)
    for expected in (
        "files",
        "file_chunks",
        "chunk_fts",
        "section_index",
        "chunk_vectors",
        "vector_meta",
        "entities",
        "file_entities",
        "search_log",
    ):
        assert expected in names


def test_schema_is_idempotent(tmp_path):
    path = tmp_path / "index.db"
    with connect(path) as first:
        first.execute(
            "INSERT INTO files (rel_path, file_name, indexed_at) VALUES (?, ?, ?)",
            ("spec/a.md", "a.md", "2026-01-01"),
        )
        first.commit()
    with connect(path) as second:  # re-running the schema must not wipe or fail
        assert second.execute("SELECT COUNT(*) FROM files").fetchone()[0] == 1


def test_fts_mirror_follows_chunk_writes(conn):
    conn.execute(
        "INSERT INTO files (file_id, rel_path, file_name, indexed_at) VALUES (1, 'spec/a.md', 'a.md', '2026-01-01')"
    )
    conn.execute(
        "INSERT INTO file_chunks (chunk_id, file_id, ordinal, chunk_text) VALUES (1, 1, 0, 'yield strength after hot forming')"
    )
    hits = conn.execute("SELECT rowid FROM chunk_fts WHERE chunk_fts MATCH 'yield'").fetchall()
    assert [row["rowid"] for row in hits] == [1]

    conn.execute("UPDATE file_chunks SET chunk_text = 'tensile strength' WHERE chunk_id = 1")
    assert conn.execute("SELECT rowid FROM chunk_fts WHERE chunk_fts MATCH 'yield'").fetchall() == []
    assert conn.execute("SELECT rowid FROM chunk_fts WHERE chunk_fts MATCH 'tensile'").fetchall() != []

    conn.execute("DELETE FROM file_chunks WHERE chunk_id = 1")
    assert conn.execute("SELECT rowid FROM chunk_fts WHERE chunk_fts MATCH 'tensile'").fetchall() == []


def test_deleting_a_file_cascades_to_its_chunks(conn):
    conn.execute(
        "INSERT INTO files (file_id, rel_path, file_name, indexed_at) VALUES (1, 'spec/a.md', 'a.md', '2026-01-01')"
    )
    conn.execute("INSERT INTO file_chunks (file_id, ordinal, chunk_text) VALUES (1, 0, 'text')")
    conn.execute("DELETE FROM files WHERE file_id = 1")
    assert conn.execute("SELECT COUNT(*) FROM file_chunks").fetchone()[0] == 0


def test_rel_path_is_unique(conn):
    conn.execute(
        "INSERT INTO files (rel_path, file_name, indexed_at) VALUES ('spec/a.md', 'a.md', '2026-01-01')"
    )
    with pytest.raises(sqlite3.IntegrityError):
        conn.execute(
            "INSERT INTO files (rel_path, file_name, indexed_at) VALUES ('spec/a.md', 'a.md', '2026-01-02')"
        )
