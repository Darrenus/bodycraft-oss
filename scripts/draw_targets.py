#!/usr/bin/env python3
"""Draw, in a seeded random order, the pages new evaluation questions are written for.

A question set grows by writing questions for pages drawn at random, not for pages someone
picked: whoever picks the topics can lean, without meaning to, towards what the system
already finds or misses. The rules below fix which pages can be drawn; the seed fixes the
order. Questions are then written for the drawn pages in that order, and the outcome for
every page looked at, written or skipped and why, is logged next to the questions.

    python3 scripts/draw_targets.py --db data/k8s-zh.db --corpus data/k8s-zh/content/zh-cn/docs \\
        --labels eval/k8s-zh/questions.md --seed 20261206

Pages that can be drawn: indexed Markdown under concepts/, tasks/, tutorials/, setup/ and
reference/, except

- section landing pages (``_index.md``), which mostly list other pages;
- generated or one-entry-per-item reference: the glossary, the API and configuration
  type references, generated kubectl and kubeadm command pages, component flag lists and
  feature gates;
- pages that already answer a question in the label file (graded 2 there), so a new
  question does not repeat a need the set already asks about.
"""

from __future__ import annotations

import argparse
import random
import re
import sqlite3
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "src"))

from bodycraft.labels import load_labels  # noqa: E402

SECTIONS = ("concepts/", "tasks/", "tutorials/", "setup/", "reference/")
EXCLUDED = (
    "reference/glossary/",
    "reference/kubernetes-api/",
    "reference/config-api/",
    "reference/kubectl/generated/",
    "reference/setup-tools/kubeadm/generated/",
    "reference/command-line-tools-reference/",
)
_TITLE = re.compile(r"^title:\s*[\"']?(.*?)[\"']?\s*$", re.MULTILINE)


def frame(conn: sqlite3.Connection, answered: set) -> list:
    paths = [row[0] for row in conn.execute("SELECT rel_path FROM files ORDER BY rel_path")]
    return [
        p
        for p in paths
        if p.startswith(SECTIONS)
        and not p.startswith(EXCLUDED)
        and Path(p).name != "_index.md"
        and p not in answered
    ]


def title(corpus: Path, rel_path: str) -> str:
    try:
        head = (corpus / rel_path).read_text(encoding="utf-8")[:2000]
    except OSError:
        return ""
    found = _TITLE.search(head)
    return found.group(1) if found else ""


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__.split("\n\n")[0])
    parser.add_argument("--db", required=True, help="index made by `bodycraft index`")
    parser.add_argument("--corpus", required=True, help="corpus root, for page titles")
    parser.add_argument("--labels", required=True, help="label file; pages graded 2 there are left out")
    parser.add_argument("--seed", type=int, required=True, help="chosen once, before drawing")
    parser.add_argument("--limit", type=int, default=0, help="print only the first N pages")
    args = parser.parse_args()

    answered = {path for q in load_labels(args.labels) for path, grade in q.gains.items() if grade == 2.0}
    with sqlite3.connect(args.db) as conn:
        pages = frame(conn, answered)
    random.Random(args.seed).shuffle(pages)
    print(f"# {len(pages)} pages can be drawn; seed {args.seed}; {len(answered)} answered pages left out")
    for number, path in enumerate(pages[: args.limit or None], start=1):
        print(f"{number:4d}  {path}  {title(Path(args.corpus), path)}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
