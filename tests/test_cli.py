import io
import json

from bodycraft.cli import main

from conftest import CORPUS


def run(*argv, stdin=""):
    out = io.StringIO()
    code = main(list(argv), out=out, stdin=io.StringIO(stdin))
    return code, out.getvalue()


def test_index_then_search(tmp_path):
    db = str(tmp_path / "index.db")
    code, out = run("index", str(CORPUS), "--db", db)
    assert code == 0 and "indexed 6 files" in out

    code, out = run("search", "持久卷的访问模式", "--db", db)
    assert code == 0
    assert "concepts/storage/持久卷.md" in out
    assert "weights  " in out and "winner" in out


def test_json_output(tmp_path):
    db = str(tmp_path / "index.db")
    run("index", str(CORPUS), "--db", db)
    code, out = run("search", "OOMKilled", "--db", db, "--json", "--no-log")
    payload = json.loads(out)
    assert code == 0
    assert payload["search_id"] is None
    assert payload["results"][0]["path"] == "tasks/configure-memory-limits.md"
    assert set(payload["results"][0]["contributions"]) >= {"file_name", "fts", "vector"}


def test_queries_from_stdin(tmp_path):
    db = str(tmp_path / "index.db")
    run("index", str(CORPUS), "--db", db)
    code, out = run("search", "--db", db, "--no-log", stdin="Pod\n\nDeployment\n")
    assert code == 0
    assert out.count("query    ") == 2


def test_missing_index_is_reported(tmp_path):
    code, out = run("search", "Pod", "--db", str(tmp_path / "missing.db"))
    assert code == 2 and "no index" in out
