import shutil

import pytest

from bodycraft.fts import find_chunks
from bodycraft.ingest import chunk_text, ingest_corpus, parse_markdown
from bodycraft.schema import connect

from conftest import CORPUS


def fts_is_consistent(conn):
    # Raises if the full-text index disagrees with the chunk table.
    conn.execute("INSERT INTO chunk_fts(chunk_fts, rank) VALUES ('integrity-check', 1)")
    return True


# --- parsing ---------------------------------------------------------------------


def test_front_matter_title_becomes_the_top_section():
    sections = parse_markdown("---\ntitle: \"持久卷\"\nweight: 3\n---\n\n正文。\n")
    assert [(s.title, s.depth, s.body) for s in sections] == [("持久卷", 0, "正文。")]


def test_headings_inside_code_fences_are_not_sections():
    text = "# 真标题\n\n```yaml\n# 注释不是标题\nkey: 1\n```\n\n## 第二节\n"
    sections = parse_markdown(text)
    assert [s.title for s in sections] == ["真标题", "第二节"]
    assert "# 注释不是标题" in sections[0].body


def test_a_fence_closes_only_with_the_same_marker():
    text = "````\n```\n# 仍在代码块里\n```\n````\n# 标题\n"
    sections = parse_markdown(text)
    assert [s.title for s in sections] == [None, "标题"]  # the code block is untitled lead-in text
    assert "# 仍在代码块里" in sections[0].body


def test_html_comments_are_dropped():
    sections = parse_markdown("# 标题\n<!--\nEnglish source text\n-->\n中文正文\n")
    assert "English" not in sections[0].body
    assert "中文正文" in sections[0].body


def test_anchors_and_section_numbers_are_split_off():
    sections = parse_markdown("## 3.2 回收策略 {#reclaim}\n## 1 概述\n## 2024 年的变更\n")
    assert [(s.number, s.title, s.depth) for s in sections] == [
        ("3.2", "回收策略", 2),
        ("1", "概述", 2),
        (None, "2024 年的变更", 2),  # a year is not a section number
    ]


def test_text_before_the_first_heading_without_a_title_has_no_section():
    sections = parse_markdown("前言。\n\n# 第一节\n内容\n")
    assert [(s.title, s.body) for s in sections] == [(None, "前言。"), ("第一节", "内容")]


# --- chunking --------------------------------------------------------------------


def test_short_paragraphs_are_packed_together():
    assert chunk_text("第一段。\n\n第二段。", max_chars=20) == ["第一段。\n\n第二段。"]


def test_chunks_never_exceed_the_limit_and_keep_all_text():
    body = "\n\n".join("这是一个句子。" * 7 for _ in range(5))
    chunks = chunk_text(body, max_chars=30)
    assert all(len(c) <= 30 for c in chunks)
    assert "".join(c.replace("\n", "") for c in chunks) == body.replace("\n", "")


def test_long_paragraphs_break_at_sentence_ends():
    chunks = chunk_text("甲" * 8 + "。" + "乙" * 8 + "。", max_chars=10)
    assert chunks == ["甲" * 8 + "。", "乙" * 8 + "。"]


def test_text_without_sentence_ends_is_cut_hard():
    assert chunk_text("x" * 25, max_chars=10) == ["x" * 10, "x" * 10, "x" * 5]


def test_chunk_size_must_be_positive():
    with pytest.raises(ValueError):
        chunk_text("text", max_chars=0)


# --- indexing a corpus -----------------------------------------------------------


def test_indexes_every_markdown_file(indexed):
    paths = [r[0] for r in indexed.execute("SELECT rel_path FROM files ORDER BY rel_path")]
    assert paths == [
        "concepts/storage/持久卷.md",
        "concepts/workloads/deployment.md",
        "faq.md",
        "reference/glossary.md",
        "tasks/configure-cpu-limits.md",
        "tasks/configure-memory-limits.md",
    ]
    for file_id, n_chunks in indexed.execute("SELECT file_id, n_chunks FROM files"):
        actual = indexed.execute("SELECT COUNT(*) FROM file_chunks WHERE file_id = ?", (file_id,)).fetchone()[0]
        assert n_chunks == actual > 0


def test_sections_carry_depth_and_number(indexed):
    rows = indexed.execute(
        "SELECT s.section_number, s.section_title, s.depth FROM section_index s "
        "JOIN files f USING (file_id) WHERE f.rel_path = 'reference/glossary.md' ORDER BY s.ordinal"
    ).fetchall()
    assert [tuple(r) for r in rows] == [
        (None, "术语表", 0),
        ("1", "工作负载", 2),
        ("1.1", "Pod", 3),
        ("1.2", "Deployment", 3),
        ("2", "存储", 2),
        ("2.1", "持久卷", 3),
    ]


def test_chunks_point_at_their_section(indexed):
    row = indexed.execute(
        "SELECT s.section_title FROM file_chunks c JOIN section_index s USING (section_id) "
        "WHERE c.chunk_text LIKE '%OOMKilled%'"
    ).fetchone()
    assert row[0] == "超出内存限制时会发生什么"


def test_comments_are_not_indexed_but_code_is(indexed):
    assert find_chunks(indexed, "assign a memory request") == []
    assert len(find_chunks(indexed, "128Mi")) == 1


def test_reindexing_is_idempotent_and_keeps_file_ids(indexed):
    before = indexed.execute("SELECT file_id, rel_path FROM files ORDER BY file_id").fetchall()
    n_chunks = indexed.execute("SELECT COUNT(*) FROM file_chunks").fetchone()[0]
    stats = ingest_corpus(indexed, CORPUS)
    assert stats.files == 6 and stats.removed == 0
    assert indexed.execute("SELECT file_id, rel_path FROM files ORDER BY file_id").fetchall() == before
    assert indexed.execute("SELECT COUNT(*) FROM file_chunks").fetchone()[0] == n_chunks
    assert len(find_chunks(indexed, "OOMKilled")) == 1  # not duplicated
    assert fts_is_consistent(indexed)


def test_edited_and_deleted_files_are_picked_up(tmp_path):
    corpus = tmp_path / "corpus"
    shutil.copytree(CORPUS, corpus)
    with connect(tmp_path / "index.db") as conn:
        ingest_corpus(conn, corpus)
        memory_id = conn.execute(
            "SELECT file_id FROM files WHERE rel_path = 'tasks/configure-memory-limits.md'"
        ).fetchone()[0]

        (corpus / "tasks" / "configure-memory-limits.md").write_text("# 新标题\n\n换成了 swap 的说明。\n", encoding="utf-8")
        (corpus / "faq.md").unlink()
        stats = ingest_corpus(conn, corpus)

        assert stats.files == 5 and stats.removed == 1
        assert find_chunks(conn, "OOMKilled") == []
        assert [cid for cid, _ in find_chunks(conn, "swap")] != []
        assert conn.execute(
            "SELECT file_id FROM files WHERE rel_path = 'tasks/configure-memory-limits.md'"
        ).fetchone()[0] == memory_id
        assert conn.execute("SELECT COUNT(*) FROM files WHERE rel_path = 'faq.md'").fetchone()[0] == 0
        assert find_chunks(conn, "Pending") == []
        assert fts_is_consistent(conn)


def test_hidden_folders_and_other_extensions_are_skipped(tmp_path):
    corpus = tmp_path / "corpus"
    (corpus / ".git").mkdir(parents=True)
    (corpus / ".git" / "notes.md").write_text("# 隐藏\n", encoding="utf-8")
    (corpus / "readme.txt").write_text("not markdown", encoding="utf-8")
    (corpus / "a.md").write_text("# 甲\n", encoding="utf-8")
    with connect(tmp_path / "index.db") as conn:
        assert ingest_corpus(conn, corpus).files == 1


def test_a_missing_corpus_folder_is_an_error(tmp_path):
    with connect(tmp_path / "index.db") as conn:
        with pytest.raises(NotADirectoryError):
            ingest_corpus(conn, tmp_path / "nope")
