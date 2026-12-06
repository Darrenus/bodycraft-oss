"""Rule-based query analysis: turn a question into search terms.

No dictionary and no model. The rules, in order:

1. A double-quoted span is kept verbatim as one term: ``"资源 限制"``.
2. The rest is split at whitespace and punctuation.
3. Chinese question and function words are cut out of each piece (``如何``, ``什么``,
   ``的`` …), which separates ``如何配置Pod的资源限制`` into ``配置``, ``Pod`` and
   ``资源限制``. Single characters that also occur inside ordinary words (``在`` in
   ``存在``, ``对`` in ``对象``) are deliberately not on the list.
4. A Latin run of two or more characters is split from adjoining Chinese, so
   ``kubectl命令`` gives ``kubectl`` and ``命令``. A single Latin letter stays attached,
   so ``B柱加强板`` stays whole.
5. English stopwords, duplicates (ignoring case) and one-character terms are dropped.
6. A Chinese run of four or more characters is kept whole *and* followed by its
   overlapping two-character pieces: ``设置内存限制`` adds ``设置``, ``置内``, ``内存``,
   ``存限``, ``限制``. This is the standard dictionary-free fallback for Chinese (the
   CJK bigram approach of Lucene's CJKAnalyzer). A file holding the whole phrase also
   holds every piece and ranks highest; a file holding only some pieces still gets
   partial credit. Quoted phrases get no pieces.

Pieces need care when they are weighted. A piece that straddles two words (``置内``)
is rare *because* it straddles them, so weighting it by rarity would let it outweigh
the real words beside it. ``retrieve`` therefore gives every piece of one phrase the
same weight, the average for the group, and weighs ordinary terms by their own
rarity. ``AnalyzedQuery.pieces`` records which terms are pieces of which phrase.

What this cannot do: tell a real word from a straddling piece. Dictionary
segmentation (jieba) is the planned comparison. Term roles (core, synonym, filter)
are part of the design and not built yet.
"""

from __future__ import annotations

import re
from dataclasses import dataclass, field
from typing import Dict, List, Tuple

# Longest first, so that 为什么 is cut before 什么.
_ZH_STOP = sorted(
    {
        "为什么", "怎么样", "是什么", "有哪些", "如何", "怎么", "怎样", "什么", "哪些", "哪个",
        "是否", "可以", "能否", "需要", "应该", "如果", "关于", "以及", "或者", "还是",
        "我们", "你们", "这个", "那个", "一下", "请问", "意思", "为何", "怎么办", "一直", "总是", "的", "吗", "呢", "吧", "和", "与",
    },
    key=len,
    reverse=True,
)
_ZH_STOP_RE = re.compile("|".join(map(re.escape, _ZH_STOP)))

_EN_STOP = {
    "a", "an", "and", "are", "can", "do", "does", "for", "from", "how", "i", "in", "is",
    "it", "of", "on", "or", "the", "to", "what", "when", "where", "which", "why", "with",
}

# Shortest Chinese run that also contributes overlapping two-character pieces.
MIN_PIECED_CHARS = 4
_CJK_RUN = re.compile(r"[\u4e00-\u9fff]+")

_QUOTED = re.compile(r'"([^"]+)"|“([^”]+)”')
# Everything that is not a letter, digit, CJK character or one of the joiners that
# belong inside identifiers (22MnB5, k8s.io, max-surge, cpu_limit).
_SEPARATORS = re.compile(r"[^\w一-鿿.\-]+")
# A boundary between a 2+ character Latin/digit run and Chinese, in either order.
_SCRIPT_BOUNDARY = re.compile(
    r"(?<=[A-Za-z0-9][A-Za-z0-9])(?=[一-鿿])|(?<=[一-鿿])(?=[A-Za-z0-9]{2})"
)


def _pieces(text: str) -> List[str]:
    out: List[str] = []
    for chunk in _SEPARATORS.split(text):
        chunk = chunk.strip(".-")
        if not chunk:
            continue
        for part in _ZH_STOP_RE.split(chunk):
            out.extend(p.strip(".-") for p in _SCRIPT_BOUNDARY.split(part))
    return out


def cjk_bigrams(term: str) -> List[str]:
    """Overlapping two-character pieces of each Chinese run of ``MIN_PIECED_CHARS`` or more."""
    out: List[str] = []
    for run in _CJK_RUN.findall(term):
        if len(run) >= MIN_PIECED_CHARS:
            out.extend(run[i : i + 2] for i in range(len(run) - 1))
    return out


@dataclass
class AnalyzedQuery:
    """The terms of a query, and which of them are pieces cut from a longer phrase."""

    terms: List[str]  # every term, without duplicates, in query order
    pieces: Dict[str, List[str]] = field(default_factory=dict)  # phrase -> its pieces


def analyze_query(query: str, *, bigrams: bool = True) -> AnalyzedQuery:
    """Analyse ``query``. See the module docstring for the rules.

    A piece that is also a term in its own right (``内存`` in ``内存 内存限制``) is kept
    as a term and not counted as a piece; a piece shared by two phrases belongs to the
    first.
    """
    units: List[Tuple[str, bool]] = []  # (term, may be cut into pieces)
    last = 0
    for match in list(_QUOTED.finditer(query)) + [None]:
        end = match.start() if match else len(query)
        for piece in _pieces(query[last:end]):
            if len(piece) >= 2 and piece.casefold() not in _EN_STOP:
                units.append((piece, True))
        if match:
            phrase = (match.group(1) or match.group(2)).strip()
            if phrase:
                units.append((phrase, False))  # quoted: verbatim, no pieces
            last = match.end()

    seen = set()
    unique_units: List[Tuple[str, bool]] = []
    for term, pieceable in units:
        if term.casefold() not in seen:
            seen.add(term.casefold())
            unique_units.append((term, pieceable))

    terms: List[str] = []
    pieces: Dict[str, List[str]] = {}
    for term, pieceable in unique_units:
        terms.append(term)
        if not (bigrams and pieceable):
            continue
        own = [p for p in dict.fromkeys(cjk_bigrams(term)) if p.casefold() not in seen]
        seen.update(p.casefold() for p in own)
        if own:
            pieces[term] = own
            terms.extend(own)
    return AnalyzedQuery(terms, pieces)


def analyze(query: str, *, bigrams: bool = True) -> List[str]:
    """Just the terms of ``analyze_query``."""
    return analyze_query(query, bigrams=bigrams).terms
