"""Labelled evaluation questions, kept as a Markdown file a person can review and edit.

The file is the single source of truth for the evaluation set. Each question looks like::

    ## q07 · troubleshoot · [x] confirmed
    Pod 一直处于 Pending 状态，怎么排查？
    - 2 tasks/debug/debug-application/debug-pods.md 调试 Pod
    - 1 concepts/workloads/pods/pod-lifecycle.md Pod 的生命周期

The heading carries an id, a question type and a confirmation box. The line after it is
the question. Each ``- <grade> <path>`` line is a relevance judgement: 2 answers the
question, 1 is partial or background; anything after the path is a note for the reader.
Pages not listed count as not relevant. A top-level ``# heading`` starts a new section:
the prose under it, up to the next question, is for the reader.

Only questions whose box is ticked are *confirmed*: a person has checked their labels.
Unconfirmed questions are drafts and must not be evaluated as human judgements.

The parser is strict on purpose. A line that starts with ``-`` but is not a valid
judgement is an error, not something to skip, because a silently dropped label changes
every metric computed from the file.
"""

from __future__ import annotations

import hashlib
import json
import re
import sqlite3
from dataclasses import dataclass, field
from pathlib import Path
from typing import Dict, Iterable, List, Optional, Tuple

QUESTION_TYPES = ("term", "howto", "paraphrase", "identifier", "troubleshoot")
GRADES = (1, 2)

_HEADING = re.compile(r"^##\s+(\S+)\s+·\s+(\S+)\s+·\s+\[([ xX])\]\s+confirmed\s*$")
_JUDGEMENT = re.compile(r"^-\s+(\d+)\s+(\S+)(?:\s+.*)?$")


@dataclass
class LabelledQuestion:
    qid: str
    qtype: str
    question: str
    confirmed: bool
    gains: Dict[str, float] = field(default_factory=dict)  # rel_path -> grade
    line: int = 0  # line number of the heading, for error messages


class LabelFileError(ValueError):
    """The file does not follow the format. ``problems`` lists every issue found."""

    def __init__(self, problems: List[str]) -> None:
        super().__init__("\n".join(problems))
        self.problems = problems


def parse_labels(text: str) -> List[LabelledQuestion]:
    """Parse a label file. Raises ``LabelFileError`` listing every problem, not just the first."""
    questions: List[LabelledQuestion] = []
    problems: List[str] = []
    current: Optional[LabelledQuestion] = None

    for number, raw in enumerate(text.splitlines(), start=1):
        line = raw.strip()
        if line.startswith("# "):
            current = None  # a new section; its prose is not part of any question
            continue
        if line.startswith("## "):
            heading = _HEADING.match(line)
            if heading is None:
                problems.append(f"line {number}: heading is not '## <id> · <type> · [ ] confirmed'")
                current = None
                continue
            qid, qtype, box = heading.groups()
            if qtype not in QUESTION_TYPES:
                problems.append(f"line {number}: {qid} has unknown type {qtype!r}; use one of {QUESTION_TYPES}")
            current = LabelledQuestion(qid, qtype, "", box.lower() == "x", line=number)
            questions.append(current)
            continue
        if current is None or not line or line.startswith(">"):
            continue  # preamble, blank line or reviewer note
        if line.startswith("-"):
            judgement = _JUDGEMENT.match(line)
            if judgement is None:
                problems.append(f"line {number}: {current.qid}: not a '- <grade> <path>' line")
                continue
            grade, path = int(judgement.group(1)), judgement.group(2)
            if grade not in GRADES:
                problems.append(f"line {number}: {current.qid}: grade {grade} is not one of {GRADES}")
            elif path in current.gains:
                problems.append(f"line {number}: {current.qid}: {path} is listed twice")
            else:
                current.gains[path] = float(grade)
            continue
        if not current.question:
            current.question = line
        else:
            problems.append(f"line {number}: {current.qid}: unexpected text after the question")

    seen: Dict[str, int] = {}
    for q in questions:
        if q.qid in seen:
            problems.append(f"line {q.line}: id {q.qid} is already used on line {seen[q.qid]}")
        seen.setdefault(q.qid, q.line)
        if not q.question:
            problems.append(f"line {q.line}: {q.qid} has no question text")
        if not q.gains:
            problems.append(f"line {q.line}: {q.qid} lists no relevant pages")
    if problems:
        raise LabelFileError(problems)
    return questions


def load_labels(path: str | Path) -> List[LabelledQuestion]:
    return parse_labels(Path(path).read_text(encoding="utf-8"))


def unknown_paths(conn: sqlite3.Connection, questions: Iterable[LabelledQuestion]) -> List[Tuple[str, str]]:
    """``(qid, path)`` for every labelled path that is not in the index."""
    indexed = {row[0] for row in conn.execute("SELECT rel_path FROM files")}
    return [(q.qid, path) for q in questions for path in q.gains if path not in indexed]


def confirmed(questions: Iterable[LabelledQuestion]) -> List[LabelledQuestion]:
    """The questions a person has checked. Only these count as human judgements."""
    return [q for q in questions if q.confirmed]


def labels_digest(questions: Iterable[LabelledQuestion]) -> str:
    """16-hex-character fingerprint of what an evaluation reads from the file.

    It covers each confirmed question's id, type, wording and judgements. Prose,
    reviewer notes, page titles and unconfirmed drafts do not change it; editing a
    confirmed question in any way that changes its score does.
    """
    canonical = json.dumps(
        [[q.qid, q.qtype, q.question, sorted(q.gains.items())] for q in sorted(confirmed(questions), key=lambda q: q.qid)],
        ensure_ascii=False,
        separators=(",", ":"),
    )
    return hashlib.sha256(canonical.encode("utf-8")).hexdigest()[:16]
