from dataclasses import replace

import pytest

from bodycraft.config import load_config, parse_config
from bodycraft.evaluate import ablation_of, ablation_systems, evaluate, parse_fusions
from bodycraft.graph import (
    ABOUT,
    MENTION,
    GraphIndex,
    _front_matter,
    build_graph,
    entry_names,
    page_aliases,
    page_mentions,
    resolve_link,
)
from bodycraft.ingest import ingest_corpus
from bodycraft.labels import LabelledQuestion
from bodycraft.retrieve import retrieve
from bodycraft.schema import connect
from bodycraft.search import search

from conftest import REPO_CONFIG

# A small corpus of its own, written for these tests: a glossary of four entries and
# three pages that tag them.
PAGES = {
    "reference/glossary/_index.md": "---\ntitle: 术语表\n---\n术语表的索引页，没有 id。\n",
    "reference/glossary/persistent-volume.md": (
        "---\ntitle: 持久卷（Persistent Volume）\nid: persistent-volume\n"
        "full_link: /zh-cn/docs/concepts/storage/persistent-volumes/\nshort_description: >\n  集群中的一块存储。\n\n"
        "aka: \ntags:\n- core-object\n---\n<!--\ntitle: Persistent Volume\nid: persistent-volume\n-->\n"
        "由管理员制备的一块存储，供 {{< glossary_tooltip text=\"Pod\" term_id=\"pod\" >}} 使用。\n"
    ),
    "reference/glossary/pod.md": (
        "---\ntitle: Pod\nid: pod\nfull_link: /docs/concepts/workloads/pods/#overview\naka:\ntags:\n- fundamental\n---\n"
        "最小的可部署单元。\n"
    ),
    "reference/glossary/horizontal-pod-autoscaler.md": (
        "---\ntitle: Pod 水平自动扩缩器\nid: horizontal-pod-autoscaler\n"
        "full-link: /zh-cn/docs/tasks/run-application/horizontal-pod-autoscale/\naka: \n  - HPA\ntags:\n- operation\n---\n"
        "自动扩缩 {{< glossary_tooltip term_id=\"pod\" >}} 副本的数量。\n"
    ),
    "reference/glossary/group-version-resource.md": (
        "---\ntitle: GroupVersionResource\nid: gvr\naka: [\"GVR\"]\nfull_link: https://example.org/gvr\n---\n"
        "API 的组、版本和资源。\n"
    ),
    "concepts/storage/persistent-volumes.md": (
        "---\ntitle: 持久卷\n---\n# 持久卷\n\n"
        "<!--\n{{< glossary_tooltip text=\"HPA\" term_id=\"horizontal-pod-autoscaler\" >}}\n-->\n"
        "{{< glossary_tooltip text=\"GVR\" term_id=\"Group-Version-Resource\" >}}{{< glossary_tooltip term_id=\"gvr\" >}}"
        "{{< glossary_tooltip text=\"Pod\" term_id=\"pod\" >}} 通过申领使用持久卷。"
        "{{< glossary_tooltip term_id=\"no-such-term\" >}}\n"
    ),
    "concepts/workloads/pods/_index.md": (
        "---\ntitle: Pod\n---\n# Pod\n\n"
        "{{< glossary_definition term_id=\"pod\" length=\"all\" >}}\n"
        "Pod 可以挂载{{< glossary_tooltip text=\"持久卷\" term_id=\"persistent-volume\" >}}。\n"
    ),
    "concepts/workloads/autoscaling/horizontal-pod-autoscale.md": (
        "---\ntitle: Pod 水平自动扩缩\naliases:\n- /zh-cn/docs/tasks/run-application/horizontal-pod-autoscale/\n---\n"
        "# Pod 水平自动扩缩\n\n根据负载扩缩 {{< glossary_tooltip text=\"Pod\" term_id=\"pod\" >}}。\n"
    ),
}


def write_corpus(root, pages=PAGES):
    for rel, text in pages.items():
        path = root / rel
        path.parent.mkdir(parents=True, exist_ok=True)
        path.write_text(text, encoding="utf-8")
    return root


@pytest.fixture()
def corpus(tmp_path):
    return write_corpus(tmp_path / "docs")


@pytest.fixture()
def graphed(tmp_path, corpus):
    """An index of the small corpus with its entity graph built."""
    with connect(tmp_path / "graph.db") as conn:
        ingest_corpus(conn, corpus)
        build_graph(conn, corpus)
        yield conn


def fid(conn, rel):
    return conn.execute("SELECT file_id FROM files WHERE rel_path = ?", (rel,)).fetchone()[0]


# --- reading the glossary -----------------------------------------------------------


def test_names_split_brackets_and_semicolons_and_add_the_api_spelling():
    assert entry_names("持久卷（Persistent Volume）", [], "persistent-volume") == (
        "持久卷", "Persistent Volume", "persistent-volume", "PersistentVolume",
    )
    assert entry_names("Pod 干扰预算(PDB)", ["PDB"], "pod-disruption-budget") == (
        "Pod 干扰预算", "PDB", "pod-disruption-budget",
    )
    assert entry_names("甲乙；丙  丁;x", [], "id") == ("甲乙", "丙 丁", "id")  # "x" is too short


def test_front_matter_reads_scalars_block_lists_and_inline_lists():
    fields = _front_matter("---\nid: gvr\naka: [\"GVR\", 'G V R']\ntags:\n  - a\n- b\nnote: >\n  - not an item key\n---\nbody")
    assert fields["id"] == "gvr" and fields["aka"] == ["GVR", "G V R"] and fields["tags"] == ["a", "b"]
    assert _front_matter("no front matter") is None


def test_site_links_resolve_to_indexed_files_or_the_page_that_took_the_address():
    paths = {"concepts/storage/persistent-volumes.md", "concepts/workloads/pods/_index.md", "new/home.md"}
    assert resolve_link("/zh-cn/docs/concepts/storage/persistent-volumes/", paths) == "concepts/storage/persistent-volumes.md"
    assert resolve_link("/docs/concepts/workloads/pods/#overview", paths) == "concepts/workloads/pods/_index.md"
    assert resolve_link("https://example.org/x", paths) is None
    assert resolve_link("", paths) is None
    assert resolve_link("/zh-cn/docs/old/home/", paths) is None
    aliases = page_aliases({"new/home.md": "---\naliases: [/zh-cn/docs/old/home/]\n---\n", "x.md": "---\naliases: [/zh-cn/docs/old/home/]\n---\n"})
    assert aliases == {"old/home": "new/home.md"}  # the first file in path order wins
    assert resolve_link("/zh-cn/docs/old/home/", paths, aliases) == "new/home.md"


def test_mentions_are_glossary_shortcodes_outside_comments_in_order_once():
    text = (
        "<!-- {{< glossary_tooltip term_id=\"hidden\" >}} -->"
        "{{< glossary_tooltip text=\"b\" term_id=\"b\" >}}{{< glossary_definition term_id=\"a\" >}}"
        "{{< glossary_tooltip term_id=\"b\" >}}{{< note >}}"
    )
    assert page_mentions(text) == ["b", "a"]


# --- building it --------------------------------------------------------------------


def test_build_links_home_pages_mentions_and_entry_pages(tmp_path, corpus):
    with connect(tmp_path / "g.db") as conn:
        ingest_corpus(conn, corpus)
        stats = build_graph(conn, corpus)
        again = build_graph(conn, corpus)  # replaces, never adds up
        rows = conn.execute(
            "SELECT e.surface, f.rel_path, l.weight FROM file_entities l JOIN entities e USING (entity_id) "
            "JOIN files f USING (file_id)"
        ).fetchall()
    links = {(term, rel): weight for term, rel, weight in rows}
    assert stats.entities == 4 and again == stats
    assert stats.unknown_terms == ["gvr", "no-such-term"]  # a tag names an entry by its file name, not its id
    assert stats.homes_missing == 1  # group-version-resource points off the site
    assert links[("persistent-volume", "concepts/storage/persistent-volumes.md")] == ABOUT
    assert links[("pod", "concepts/workloads/pods/_index.md")] == ABOUT  # the home page also tags it: the stronger link
    assert links[("pod", "concepts/storage/persistent-volumes.md")] == MENTION
    assert links[("group-version-resource", "reference/glossary/group-version-resource.md")] == MENTION  # its own page
    assert links[("group-version-resource", "concepts/storage/persistent-volumes.md")] == MENTION  # case ignored
    # read through full-link and the moved page's alias
    assert links[("horizontal-pod-autoscaler", "concepts/workloads/autoscaling/horizontal-pod-autoscale.md")] == ABOUT
    # a tag inside an HTML comment is the English original, not a link
    assert ("horizontal-pod-autoscaler", "concepts/storage/persistent-volumes.md") not in links
    assert stats.about == 3 and stats.links == len(links)


def test_build_refuses_another_corpus_and_a_corpus_without_a_glossary(tmp_path, corpus):
    with connect(tmp_path / "g.db") as conn:
        ingest_corpus(conn, corpus)
        (corpus / "extra.md").write_text("# 多出来的页\n", encoding="utf-8")
        with pytest.raises(ValueError, match="not the corpus"):
            build_graph(conn, corpus)
    bare = write_corpus(tmp_path / "bare", {"a.md": "# a\n"})
    with connect(tmp_path / "bare.db") as conn:
        ingest_corpus(conn, bare)
        with pytest.raises(ValueError, match="no glossary entries"):
            build_graph(conn, bare)


def test_a_duplicate_glossary_id_is_refused_and_the_old_graph_kept(tmp_path, corpus):
    with connect(tmp_path / "g.db") as conn:
        ingest_corpus(conn, corpus)
        first = build_graph(conn, corpus)
        (corpus / "reference/glossary/more").mkdir()
        (corpus / "reference/glossary/more/pod.md").write_text("---\ntitle: Pod\nid: pod\n---\n", encoding="utf-8")
        ingest_corpus(conn, corpus)
        with pytest.raises(ValueError, match="glossary name 'pod'"):
            build_graph(conn, corpus)
        assert conn.execute("SELECT value FROM graph_meta WHERE key = 'digest'").fetchone()[0] == first.digest


def test_load_refuses_an_index_without_a_graph_or_changed_since(tmp_path, corpus):
    with connect(tmp_path / "g.db") as conn:
        ingest_corpus(conn, corpus)
        with pytest.raises(RuntimeError, match="no entity graph"):
            GraphIndex.load(conn)
        build_graph(conn, corpus)
        GraphIndex.load(conn)
        (corpus / "extra.md").write_text("# 多出来的页\n", encoding="utf-8")
        ingest_corpus(conn, corpus)
        with pytest.raises(RuntimeError, match="has changed"):
            GraphIndex.load(conn)


# --- using it -----------------------------------------------------------------------


def test_a_question_names_the_longest_entity_and_ascii_names_keep_their_word_boundaries(graphed):
    graph = GraphIndex.load(graphed)
    assert graph.entities("Pod 水平自动扩缩器怎么配置") == ["horizontal-pod-autoscaler"]  # not pod
    assert graph.entities("hpa和持久卷") == ["horizontal-pod-autoscaler", "persistent-volume"]
    assert graph.entities("PodSecurity 与 apod") == []
    assert graph.entities("persistentvolume 的 pod") == ["persistent-volume", "pod"]
    assert graph.entities("persistent   volume") == ["persistent-volume"]  # runs of white space are one space
    assert graph.entities("") == []


def test_rates_weigh_home_pages_above_mentions_and_rare_entities_above_common_ones(graphed):
    graph = GraphIndex.load(graphed)
    pv_home = fid(graphed, "concepts/storage/persistent-volumes.md")
    pods_home = fid(graphed, "concepts/workloads/pods/_index.md")
    rates = graph.rates("持久卷")
    assert rates[pv_home] == 1.0 and rates[pods_home] == 0.5
    both = graph.rates("持久卷和 Pod")
    # pod is linked to more files than persistent-volume, so it weighs less
    assert both[pv_home] > both[pods_home]
    assert graph.rates("没有实体的问题") == {}
    gvr = graph.rates("GVR")
    assert gvr[fid(graphed, "reference/glossary/group-version-resource.md")] == 0.5
    assert graph.rates("group-version-resource") == gvr and graph.rates("gvr 的 id 不是名字") == gvr  # aka GVR


def test_the_graph_flag_is_off_by_default_and_leaves_the_fingerprint_alone():
    raw = {"profiles": {"p": {"scores": {d: 1 for d in ("file_name", "file_path", "section", "fts", "vector", "graph")}}}}
    off = parse_config(raw)
    assert off.graph is False
    assert parse_config({**raw, "graph": False}).digest == off.digest
    assert parse_config({**raw, "graph": True}).digest != off.digest
    with pytest.raises(ValueError, match="graph"):
        parse_config({**raw, "graph": "yes"})
    assert load_config(REPO_CONFIG).graph is False


def test_files_only_the_graph_found_join_the_candidates(graphed):
    gvr_page = fid(graphed, "reference/glossary/group-version-resource.md")
    _, matches = retrieve(graphed, ["没有这个词"], graph_rates={gvr_page: 0.5})
    assert [(m.rel_path, m.rates["graph"], m.matched) for m in matches] == [
        ("reference/glossary/group-version-resource.md", 0.5, {"graph": []})
    ]
    _, matches = retrieve(graphed, [], graph_rates={gvr_page: 0.5})
    assert len(matches) == 1


def test_search_runs_the_graph_path_only_when_the_weights_turn_it_on(graphed):
    config = load_config(REPO_CONFIG)
    graph = GraphIndex.load(graphed)
    off = search(graphed, "持久卷", config, log=False)
    assert not off.graph and all(f.rates["graph"] == 0.0 for f in off.results)
    with pytest.raises(ValueError, match="no entity graph"):
        search(graphed, "持久卷", replace(config, graph=True), log=False)
    on = search(graphed, "持久卷", replace(config, graph=True), log=False, graph=graph)
    assert on.graph and on.results[0].rel_path == "concepts/storage/persistent-volumes.md"
    assert on.results[0].rates["graph"] == 1.0


def test_adding_the_graph_changes_no_other_system_and_switching_it_off_gives_back_the_weights(graphed):
    config = replace(load_config(REPO_CONFIG), segmenter="bigram")
    graph = GraphIndex.load(graphed)
    qs = [
        LabelledQuestion("q1", "term", "持久卷是什么", True, {"concepts/storage/persistent-volumes.md": 2.0}),
        LabelledQuestion("q2", "howto", "HPA 怎么扩缩", True, {"concepts/workloads/autoscaling/horizontal-pod-autoscale.md": 2.0}),
    ]
    fusions = [("section", "fts")]
    before = {(r.system, r.unit_share): r.per_question for r in evaluate(graphed, qs, config, (0.5,), fusions=fusions)}
    runs = evaluate(
        graphed, qs, config, (0.5,), fusions=fusions + [("section", "fts", "graph")], ablate=True, graph=graph
    )
    after = {(r.system, r.unit_share): r for r in runs}
    for key, per_question in before.items():
        assert after[key].per_question == per_question, key
    assert {"graph", "weights+graph", "rrf:section+fts+graph"} <= {system for system, _ in after}
    assert after[("weights+graph-graph", 0.5)].per_question == after[("weights", 0.5)].per_question
    assert after[("graph", None)].first_hit == {"q1": 1, "q2": 1}
    names = [r.system for r in runs]
    assert names.index("weights+graph") < names.index("weights+graph-fts")
    assert sorted(r.system for r in runs if ablation_of(r.system)) == sorted(ablation_systems(config, graph=True))
    with pytest.raises(ValueError, match="entity graph"):
        evaluate(graphed, qs, config, (0.5,), fusions=[("section", "graph")])


def test_the_graph_is_a_path_to_fuse_only_when_it_is_loaded():
    with pytest.raises(ValueError, match="needs --graph"):
        parse_fusions(["section,graph"])
    assert parse_fusions(["section,graph"], ("section", "fts", "graph")) == [("section", "graph")]
