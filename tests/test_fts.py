import pytest

from bodycraft.fts import find_chunks
from bodycraft.schema import connect

CHUNKS = {
    1: "车门内板的屈服强度要求",
    2: "车身B柱加强板选用 22MnB5 热成形钢",
    3: "Door inner panel yield strength after hot forming",
    4: "密封条压缩量不小于 30%",
    5: "立柱",
}


@pytest.fixture()
def conn(tmp_path):
    with connect(tmp_path / "index.db") as c:
        c.execute("INSERT INTO files (file_id, rel_path, file_name, indexed_at) VALUES (1, 'a.md', 'a.md', '2026-01-01')")
        for chunk_id, text in CHUNKS.items():
            c.execute(
                "INSERT INTO file_chunks (chunk_id, file_id, ordinal, chunk_text) VALUES (?, 1, ?, ?)",
                (chunk_id, chunk_id, text),
            )
        yield c


def ids(rows):
    return sorted(chunk_id for chunk_id, _ in rows)


def test_a_chinese_word_inside_a_sentence_is_found(conn):
    # The regression this module exists for: with the unicode61 tokenizer this
    # query returned nothing, because the whole sentence was a single token.
    rows = find_chunks(conn, "屈服强度")
    assert ids(rows) == [1]
    assert rows[0][1] is not None  # indexed path, so it carries a BM25 score


def test_a_two_character_chinese_word_falls_back_to_a_substring_scan(conn):
    rows = find_chunks(conn, "车门")
    assert ids(rows) == [1]
    assert rows[0][1] is None  # scan path: same rows, no BM25 score


def test_mixed_script_terms_match_on_either_path(conn):
    assert ids(find_chunks(conn, "B柱")) == [2]      # two characters: scan
    assert ids(find_chunks(conn, "B柱加强")) == [2]  # four characters: index


def test_part_numbers_and_english_are_case_insensitive(conn):
    assert ids(find_chunks(conn, "22mnb5")) == [2]
    assert ids(find_chunks(conn, "YIELD")) == [3]


def test_a_single_character_matches_wherever_it_appears(conn):
    assert ids(find_chunks(conn, "柱")) == [2, 5]


def test_punctuation_and_wildcards_are_literal(conn):
    assert ids(find_chunks(conn, "%")) == [4]  # not "match everything"
    assert find_chunks(conn, "_") == []         # not "any one character"
    assert find_chunks(conn, 'say "hi" OR x') == []  # FTS5 syntax is quoted away, no error


def test_a_blank_term_returns_nothing(conn):
    assert find_chunks(conn, "   ") == []


def test_indexed_results_come_back_best_first(conn):
    conn.execute(
        "INSERT INTO file_chunks (chunk_id, file_id, ordinal, chunk_text) VALUES (6, 1, 6, ?)",
        ("屈服强度" + "，其余说明文字" * 40,),
    )
    rows = find_chunks(conn, "屈服强度")
    assert [chunk_id for chunk_id, _ in rows] == [1, 6]  # the short, focused chunk ranks first
    assert rows[0][1] <= rows[1][1]  # SQLite's bm25(): lower is better
