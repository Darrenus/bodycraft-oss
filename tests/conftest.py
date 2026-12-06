from pathlib import Path

import pytest

from bodycraft.ingest import ingest_corpus
from bodycraft.schema import connect

CORPUS = Path(__file__).parent / "fixtures" / "corpus"
REPO_CONFIG = Path(__file__).parents[1] / "config" / "strategy_weights.json"


@pytest.fixture()
def indexed(tmp_path):
    """A connection to an index of the fixture corpus."""
    with connect(tmp_path / "index.db") as conn:
        ingest_corpus(conn, CORPUS)
        yield conn
