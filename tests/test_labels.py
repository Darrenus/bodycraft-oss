import pytest

from bodycraft.labels import LabelFileError, confirmed, labels_digest, load_labels, parse_labels, unknown_paths

GOOD = """# Title

Free text before the first question is ignored.

## q01 · term · [x] confirmed
持久卷有哪几种访问模式？
- 2 concepts/storage/持久卷.md 持久卷
- 1 reference/glossary.md
> a reviewer note is ignored

## q02 · howto · [ ] confirmed
如何设置内存限制？
- 2 tasks/configure-memory-limits.md
"""


def test_parses_questions_grades_and_confirmation():
    q1, q2 = parse_labels(GOOD)
    assert (q1.qid, q1.qtype, q1.question, q1.confirmed) == ("q01", "term", "持久卷有哪几种访问模式？", True)
    assert q1.gains == {"concepts/storage/持久卷.md": 2.0, "reference/glossary.md": 1.0}
    assert q2.confirmed is False
    assert [q.qid for q in confirmed([q1, q2])] == ["q01"]


def test_a_capital_x_also_confirms():
    assert parse_labels(GOOD.replace("[ ] confirmed", "[X] confirmed"))[1].confirmed


@pytest.mark.parametrize(
    "broken, message",
    [
        (GOOD.replace("- 1 reference/glossary.md", "- reference/glossary.md"), "not a '- <grade> <path>' line"),
        (GOOD.replace("- 1 reference/glossary.md", "- 3 reference/glossary.md"), "grade 3"),
        (GOOD.replace("· howto ·", "· how-to ·"), "unknown type"),
        (GOOD.replace("## q02", "## q01"), "already used"),
        (GOOD.replace("## q02 · howto · [ ] confirmed", "## q02 howto"), "heading is not"),
        (GOOD + "- 1 tasks/configure-memory-limits.md\n", "listed twice"),
        (GOOD.replace("如何设置内存限制？\n", "如何设置内存限制？\n第二行问题\n"), "unexpected text"),
        (GOOD + "\n## q03 · term · [ ] confirmed\n只有问题\n", "lists no relevant pages"),
    ],
)
def test_format_errors_are_reported_not_skipped(broken, message):
    with pytest.raises(LabelFileError) as error:
        parse_labels(broken)
    assert any(message in p for p in error.value.problems)


def test_every_problem_is_reported_at_once():
    broken = GOOD.replace("- 1 reference/glossary.md", "- x").replace("· howto ·", "· nope ·")
    with pytest.raises(LabelFileError) as error:
        parse_labels(broken)
    assert len(error.value.problems) == 2


def test_paths_are_checked_against_the_index(indexed):
    questions = parse_labels(GOOD.replace("reference/glossary.md", "reference/missing.md"))
    assert unknown_paths(indexed, questions) == [("q01", "reference/missing.md")]


def test_the_shipped_question_file_parses():
    from conftest import REPO_CONFIG

    questions = load_labels(REPO_CONFIG.parents[1] / "eval" / "k8s-zh" / "questions.md")
    assert len(questions) >= 30
    assert len({q.qid for q in questions}) == len(questions)


def test_a_section_heading_ends_the_question_before_it():
    text = (
        "# Batch 1\n## q01 · term · [x] confirmed\n持久卷？\n- 2 a.md\n\n"
        "# Batch 2\nHow this batch was drafted, in prose.\n\n"
        "## q02 · term · [ ] confirmed\n草稿？\n- 1 b.md\n"
    )
    questions = parse_labels(text)
    assert [q.qid for q in questions] == ["q01", "q02"] and questions[0].gains == {"a.md": 2.0}
    assert labels_digest(questions) == labels_digest(parse_labels(text.replace("in prose", "differently")))
