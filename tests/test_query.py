import pytest

from bodycraft.query import analyze, analyze_query, cjk_bigrams


@pytest.mark.parametrize(
    "query, terms",
    [
        ("如何配置Pod的资源限制", ["配置", "Pod", "资源限制"]),
        ("kubectl命令怎么用", ["kubectl", "命令"]),
        ("B柱加强板的材料是什么", ["B柱加强板", "材料"]),  # a single Latin letter stays attached
        ("22MnB5热成形钢", ["22MnB5", "热成形钢"]),
        ("为什么 Pod 一直 Pending", ["Pod", "Pending"]),
        ("How to set the CPU limit for a container?", ["set", "CPU", "limit", "container"]),
        ("max-surge 和 max_unavailable 是什么意思", ["max-surge", "max_unavailable"]),
        ("持久卷，访问模式？", ["持久卷", "访问模式"]),
    ],
)
def test_splitting_rules(query, terms):
    assert analyze(query, bigrams=False) == terms


def test_quoted_phrases_are_kept_verbatim_and_in_place():
    assert analyze('设置 "资源 限制" 的方法') == ["设置", "资源 限制", "方法"]
    assert analyze("“滚动 更新”") == ["滚动 更新"]


def test_duplicates_are_dropped_ignoring_case():
    assert analyze("Pod pod POD 容器 容器") == ["Pod", "容器"]


def test_words_containing_a_stop_character_are_not_broken():
    # 在/对/有 are not on the stop list because they occur inside words.
    assert analyze("存在的对象") == ["存在", "对象"]


def test_long_chinese_runs_add_overlapping_pieces_after_the_whole_phrase():
    assert analyze("设置内存限制") == ["设置内存限制", "设置", "置内", "内存", "存限", "限制"]


def test_pieces_cover_only_the_chinese_part_and_skip_short_runs():
    assert cjk_bigrams("B柱加强板") == ["柱加", "加强", "强板"]
    assert cjk_bigrams("持久卷") == []  # under four characters: the trigram index handles it whole
    assert cjk_bigrams("Deployment") == []


def test_pieces_already_present_are_not_repeated():
    assert analyze("内存 内存限制") == ["内存", "内存限制", "存限", "限制"]


def test_quoted_phrases_get_no_pieces():
    assert analyze('"设置内存限制"') == ["设置内存限制"]


def test_nothing_searchable():
    assert analyze("") == []
    assert analyze("如何？的吗") == []


def test_the_analysis_records_which_terms_are_pieces_of_which_phrase():
    analyzed = analyze_query("持久卷 访问模式")
    assert analyzed.terms == ["持久卷", "访问模式", "访问", "问模", "模式"]
    assert analyzed.pieces == {"访问模式": ["访问", "问模", "模式"]}


def test_a_word_typed_on_its_own_is_not_a_piece():
    analyzed = analyze_query("内存限制 内存")
    assert analyzed.pieces == {"内存限制": ["存限", "限制"]}
    assert "内存" in analyzed.terms


def test_a_piece_shared_by_two_phrases_belongs_to_the_first():
    analyzed = analyze_query("内存限制 内存请求")
    assert analyzed.pieces == {"内存限制": ["内存", "存限", "限制"], "内存请求": ["存请", "请求"]}


def test_unknown_segmenter_is_rejected():
    import pytest

    from bodycraft.query import analyze_query

    with pytest.raises(ValueError, match="unknown segmenter"):
        analyze_query("Pod", segmenter="nope")


def test_jieba_gives_real_words_as_ordinary_terms():
    import pytest

    pytest.importorskip("jieba")
    from bodycraft.query import analyze_query

    analyzed = analyze_query("怎么把配置文件以文件的形式挂载进 Pod？", segmenter="jieba")
    assert {"配置文件", "文件", "形式", "挂载", "Pod"} <= set(analyzed.terms)
    assert "件以" not in analyzed.terms and "式挂" not in analyzed.terms  # no straddling pieces
    assert not any(len(t) == 1 for t in analyzed.terms)  # one-character words are left out
    assert analyzed.pieces == {}  # words are weighted on their own, not as a group
    assert analyzed.terms[0] == "把配置文件以文件"  # the run itself is still a term


def test_jieba_leaves_quoted_phrases_alone():
    import pytest

    pytest.importorskip("jieba")
    from bodycraft.query import analyze

    assert analyze('"配置文件挂载"', segmenter="jieba") == ["配置文件挂载"]
