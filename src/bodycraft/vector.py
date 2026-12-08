"""The vector path: chunks embedded once, questions matched by cosine similarity.

**What is embedded.** Each chunk is embedded together with the title of the section it
sits in (``section title`` + newline + ``chunk text``), because a chunk on its own
often does not say what it is about. ``bodycraft embed`` does this once for the whole
index and stores one vector per chunk (``chunk_vectors``), with a fingerprint of the
text it embedded; ``vector_meta`` records which embedder made them. Vectors of two
embedders never mix, and a vector whose chunk text has changed is stale: searching
refuses to run until ``bodycraft embed`` has brought every chunk up to date.

**Scoring.** Vectors have unit length, so the cosine of two is their dot product. A
question is embedded the same way and compared with every chunk; a file scores the
cosine of its best chunk, the same best-unit idea the section and full-text paths use.
The path's hits are the ``VECTOR_TOP_K`` files with the highest scores (ties broken by
path, as everywhere). Every file has some cosine with every question, so without a cut
every file would be a hit; 100 is a fixed choice, not a tuned one.

**Rate.** The literal paths' rates run from 0 (nothing found) to 1 (every term found),
and the profiles weigh all paths on that scale. Raw cosines do not use it: with the
default model, on questions made up for the purpose (not from the evaluation set), the
best file scored 0.65 to 0.76, the 100th 0.48 to 0.65 and the median file 0.38 to
0.51, so a cosine rate would add nearly the same amount to every hit. The rate is therefore
relative to the question: the best file gets 1, and the rest fall linearly towards the
first file below the cut, which would get 0 (``floor``; 0 if there is none, or if its
cosine is negative). Single-path rankings and rank fusion use only the order, which this
does not change; only the weighted profiles see the scale. The cost is that the best
file gets 1 even when nothing in the corpus is close to the question. This was fixed
before the path was run on the evaluation set.

**Embedders.**

- A sentence-transformers model, pinned to a revision so the vectors can be rebuilt
  exactly: by default ``BAAI/bge-small-zh-v1.5`` (512 dimensions, MIT licence). It needs
  the optional dependencies (``pip install -e ".[vector]"``). A question is embedded
  with the model card's retrieval instruction in front (``query`` form
  ``"instruction"``) or as it is (``"plain"``); the card leaves the choice to
  measurement.
- ``hash``: character bigrams and ASCII words hashed into 256 dimensions. It is lexical,
  not semantic, and exists so that tests and offline runs exercise the whole pipeline
  without a model. Its numbers mean nothing about the vector path.

**Determinism.** A question is embedded on its own (a batch of one) on the CPU unless
asked otherwise, and the similarities are computed in float64 from the stored float32
vectors, so the same index and question give the same vector and the same ranking from
one run to the next (checked byte for byte across processes). Chunk vectors are
reproducible given the same batches; embedding them in batches of another size can
change their last bits (shorter texts are padded to the longest in a batch), which is
one reason they are stored once rather than recomputed.
"""

from __future__ import annotations

import hashlib
import re
import sqlite3
import time
import zlib
from dataclasses import dataclass
from datetime import datetime, timezone
from typing import Callable, Dict, List, Mapping, Optional, Sequence, Tuple

import numpy as np

from .config import VECTOR_QUERIES

VECTOR_TOP_K = 100
DEFAULT_MODEL = "BAAI/bge-small-zh-v1.5"
DEFAULT_REVISION = "7999e1d3359715c523056ef9478215996d62a620"
HASH_EMBEDDER = "hash"
TEXT_RECIPE = "section-title+chunk"
# The retrieval instruction each model's card gives for short questions.
QUERY_INSTRUCTIONS = {"BAAI/bge-small-zh-v1.5": "为这个句子生成表示以用于检索相关文章："}


class VectorsMissing(RuntimeError):
    """The index has no usable vectors for the vector path."""


def embed_text(section_title: Optional[str], chunk_text: str) -> str:
    """The text a chunk is embedded as. See "What is embedded"."""
    return f"{section_title}\n{chunk_text}" if section_title else chunk_text


def text_digest(text: str) -> str:
    return hashlib.sha256(text.encode("utf-8")).hexdigest()[:16]


def _unit(matrix: np.ndarray) -> np.ndarray:
    norms = np.linalg.norm(matrix, axis=1, keepdims=True)
    return np.divide(matrix, norms, out=np.zeros_like(matrix), where=norms > 0)


# --- embedders -------------------------------------------------------------------


class HashEmbedder:
    """A deterministic, lexical stand-in for a model. See "Embedders"."""

    _ASCII_WORD = re.compile(r"[a-z0-9]+")
    _CJK = re.compile(r"[㐀-鿿]+")

    def __init__(self, dim: int = 256) -> None:
        self.dim = dim
        self.name = f"{HASH_EMBEDDER}-{dim}"

    def _features(self, text: str) -> List[str]:
        text = text.casefold()
        features = self._ASCII_WORD.findall(text)
        for run in self._CJK.findall(text):
            features += [run[i : i + 2] for i in range(len(run) - 1)] or [run]
        return features

    def encode_texts(self, texts: Sequence[str]) -> np.ndarray:
        out = np.zeros((len(texts), self.dim), dtype=np.float32)
        for row, text in enumerate(texts):
            for feature in self._features(text):
                code = zlib.crc32(feature.encode("utf-8"))  # stable across runs, unlike hash()
                out[row, code % self.dim] += 1.0 if code & 1 << 31 else -1.0
        return _unit(out)

    def encode_query(self, text: str, form: str) -> np.ndarray:
        return self.encode_texts([text])[0]


class ModelEmbedder:
    """A sentence-transformers model at a pinned revision."""

    def __init__(self, model: str = DEFAULT_MODEL, revision: str = DEFAULT_REVISION, device: str = "cpu") -> None:
        try:
            from sentence_transformers import SentenceTransformer
        except ImportError as error:  # pragma: no cover - depends on the environment
            raise RuntimeError(
                'the vector path needs the optional dependencies: pip install -e ".[vector]"'
            ) from error
        self.model_name, self.revision = model, revision
        self.name = f"{model}@{revision}"
        try:  # the cached copy first: no network call once the model has been downloaded
            self._model = SentenceTransformer(model, revision=revision, device=device, local_files_only=True)
        except (OSError, ValueError):
            self._model = SentenceTransformer(model, revision=revision, device=device)
        dimension = getattr(self._model, "get_embedding_dimension", None)  # renamed in sentence-transformers 6
        self.dim = int((dimension or self._model.get_sentence_embedding_dimension)())

    def encode_texts(self, texts: Sequence[str], batch_size: int = 32) -> np.ndarray:
        vectors = self._model.encode(
            list(texts), batch_size=batch_size, normalize_embeddings=True, convert_to_numpy=True, show_progress_bar=False
        )
        return np.asarray(vectors, dtype=np.float32)

    def encode_query(self, text: str, form: str) -> np.ndarray:
        if form not in VECTOR_QUERIES:
            raise ValueError(f"unknown query form {form!r}; use one of {VECTOR_QUERIES}")
        if form == "instruction":
            if self.model_name not in QUERY_INSTRUCTIONS:
                raise ValueError(f"no retrieval instruction is known for {self.model_name}; use vector_query \"plain\"")
            text = QUERY_INSTRUCTIONS[self.model_name] + text
        return self.encode_texts([text])[0]


def make_embedder(model: str, revision: Optional[str] = None, device: str = "cpu"):
    """``hash`` or ``hash-N`` for the stand-in; anything else is a sentence-transformers model."""
    if model == HASH_EMBEDDER or model.startswith(HASH_EMBEDDER + "-"):
        return HashEmbedder(int(model.split("-", 1)[1]) if "-" in model else 256)
    if revision is None:
        if model != DEFAULT_MODEL:
            raise ValueError(f"pin a revision for {model}: vectors must be rebuildable exactly")
        revision = DEFAULT_REVISION
    return ModelEmbedder(model, revision, device)


def embedder_from_name(name: str, device: str = "cpu"):
    """The embedder that ``vector_meta`` names: ``hash-256`` or ``model@revision``."""
    if name.startswith(HASH_EMBEDDER + "-"):
        return make_embedder(name)
    model, _, revision = name.partition("@")
    return make_embedder(model, revision or None, device)


# --- building and reading the vectors ----------------------------------------------


def _meta(conn: sqlite3.Connection) -> Dict[str, str]:
    return {row[0]: row[1] for row in conn.execute("SELECT key, value FROM vector_meta")}


def _chunks(conn: sqlite3.Connection, order: str) -> List[Tuple[int, int, str, Optional[str], Optional[bytes]]]:
    return conn.execute(
        "SELECT c.chunk_id, c.file_id, c.chunk_text, s.section_title, v.text_digest, v.vector "
        "FROM file_chunks AS c "
        "LEFT JOIN section_index AS s ON s.section_id = c.section_id "
        "LEFT JOIN chunk_vectors AS v ON v.chunk_id = c.chunk_id "
        f"ORDER BY {order}"
    ).fetchall()


@dataclass
class EmbedStats:
    embedded: int
    current: int  # chunks whose vector was already up to date
    seconds: float
    embedder: str


def embed_chunks(
    conn: sqlite3.Connection,
    embedder,
    *,
    batch_size: int = 64,
    replace: bool = False,
    progress: Optional[Callable[[int, int], None]] = None,
) -> EmbedStats:
    """Embed every chunk that has no current vector. See "What is embedded"."""
    made_by = _meta(conn).get("embedder")
    if made_by is not None and made_by != embedder.name:
        if not replace:
            raise ValueError(f"the vectors in this index were made by {made_by}; pass --replace to rebuild them with {embedder.name}")
        with conn:
            conn.execute("DELETE FROM chunk_vectors")
            conn.execute("DELETE FROM vector_meta")
    todo: List[Tuple[int, str, str]] = []
    current = 0
    for chunk_id, _, chunk, title, digest, _ in _chunks(conn, "c.chunk_id"):
        text = embed_text(title, chunk)
        fingerprint = text_digest(text)
        if digest == fingerprint:
            current += 1
        else:
            todo.append((chunk_id, text, fingerprint))
    start = time.perf_counter()
    for at in range(0, len(todo), batch_size):
        batch = todo[at : at + batch_size]
        vectors = embedder.encode_texts([text for _, text, _ in batch])
        rows = [
            (chunk_id, fingerprint, np.asarray(vector, dtype="<f4").tobytes())
            for (chunk_id, _, fingerprint), vector in zip(batch, vectors)
        ]
        with conn:  # one transaction per batch: an interrupted run keeps what it finished
            conn.executemany(
                "INSERT OR REPLACE INTO chunk_vectors (chunk_id, text_digest, vector) VALUES (?, ?, ?)", rows
            )
        if progress:
            progress(min(at + batch_size, len(todo)), len(todo))
    with conn:
        for key, value in (
            ("embedder", embedder.name),
            ("dim", str(embedder.dim)),
            ("text", TEXT_RECIPE),
            ("updated_at", datetime.now(timezone.utc).isoformat(timespec="seconds")),
        ):
            conn.execute("INSERT OR REPLACE INTO vector_meta (key, value) VALUES (?, ?)", (key, value))
    return EmbedStats(len(todo), current, time.perf_counter() - start, embedder.name)


@dataclass
class VectorIndex:
    """Every chunk vector in memory, grouped by file."""

    embedder_name: str
    matrix: np.ndarray  # (chunks, dim), float64, rows grouped by file
    starts: np.ndarray  # first row of each file's block
    block_files: List[int]  # file id of each block
    paths: Dict[int, str]  # file id -> rel_path

    @classmethod
    def load(cls, conn: sqlite3.Connection) -> "VectorIndex":
        meta = _meta(conn)
        if "embedder" not in meta:
            raise VectorsMissing("this index has no vectors; run `bodycraft embed --db ...` first")
        if meta.get("text") != TEXT_RECIPE:
            raise VectorsMissing(f"the vectors were made from {meta.get('text')!r} text; run `bodycraft embed --replace`")
        rows = _chunks(conn, "c.file_id, c.chunk_id")
        stale = sum(1 for _, _, chunk, title, digest, _ in rows if digest != text_digest(embed_text(title, chunk)))
        if stale:
            raise VectorsMissing(f"{stale} of {len(rows)} chunks have no current vector; run `bodycraft embed --db ...`")
        dim = int(meta["dim"])
        matrix = np.frombuffer(b"".join(row[5] for row in rows), dtype="<f4").reshape(len(rows), dim)
        files = [row[1] for row in rows]
        starts = [n for n, file_id in enumerate(files) if n == 0 or files[n - 1] != file_id]
        paths = {row[0]: row[1] for row in conn.execute("SELECT file_id, rel_path FROM files")}
        return cls(meta["embedder"], matrix.astype(np.float64), np.asarray(starts), [files[n] for n in starts], paths)

    def file_scores(self, query: np.ndarray) -> Dict[int, float]:
        """Per file, the cosine of its best chunk with ``query`` (a unit vector)."""
        if not self.block_files:
            return {}
        # numpy 2.0 on macOS's Accelerate raises floating-point warnings from matmul on
        # perfectly finite data; they are silenced here, and the result is checked instead.
        with np.errstate(all="ignore"):
            sims = self.matrix @ np.asarray(query, dtype=np.float64)
        if not np.isfinite(sims).all():
            raise FloatingPointError("vector similarities are not all finite; check the stored vectors")
        best = np.maximum.reduceat(sims, self.starts)
        return dict(zip(self.block_files, best.tolist()))

    def top_rates(self, query: np.ndarray, top_k: int = VECTOR_TOP_K) -> Dict[int, float]:
        """The path's hits and their rates. See "Scoring" and "Rate"."""
        ranked = sorted(self.file_scores(query).items(), key=lambda item: (-item[1], self.paths[item[0]]))
        top = ranked[:top_k]
        floor = max(0.0, ranked[top_k][1]) if len(ranked) > top_k else 0.0
        best = top[0][1] if top else 0.0
        if best <= floor:
            return {}
        return {file_id: (score - floor) / (best - floor) for file_id, score in top if score > floor}


class VectorSearch:
    """A vector index and the embedder that made it, ready to answer questions."""

    def __init__(self, index: VectorIndex, embedder) -> None:
        if embedder.name != index.embedder_name:
            raise ValueError(f"the index holds vectors of {index.embedder_name}, not {embedder.name}")
        self.index, self.embedder = index, embedder
        self._queries: Dict[Tuple[str, str], np.ndarray] = {}

    @classmethod
    def load(cls, conn: sqlite3.Connection, device: str = "cpu") -> "VectorSearch":
        index = VectorIndex.load(conn)
        return cls(index, embedder_from_name(index.embedder_name, device))

    def rates(self, question: str, form: str, top_k: int = VECTOR_TOP_K) -> Dict[int, float]:
        key = (question, form)
        if key not in self._queries:
            self._queries[key] = self.embedder.encode_query(question, form)
        return self.index.top_rates(self._queries[key], top_k)

    def ranking(self, rates: Mapping[int, float]) -> List[Tuple[str, float]]:
        """``rates`` as a ranking of paths, best first, ties broken by path."""
        return sorted(((self.index.paths[f], r) for f, r in rates.items()), key=lambda hit: (-hit[1], hit[0]))
