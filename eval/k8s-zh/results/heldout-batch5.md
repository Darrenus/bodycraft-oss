# Evaluation: heldout half

- date: 2026-12-09
- labels: `eval/k8s-zh/questions.md`, digest `65b4c5cbcde67909`; 150 questions in this half
- subset: only the questions added after `split-4.json`; the rest of this half is left out
- split: `eval/k8s-zh/split-5.json`, seed 202612105; extends `split-4.json` (digest `9f208330da0918a0`)
- index: `data/k8s-zh.db`, 1697 files
- weights: `config/strategy_weights.json`, digest `68304e49e44b5c6d`; configured unit_share 0.5, segmenter jieba
- vectors: `BAAI/bge-small-zh-v1.5@7999e1d3359715c523056ef9478215996d62a620`, 17574 chunks, top 100 files per question; question form instruction
- other weights: `without-semantic` = `eval/k8s-zh/candidates/vector-without-semantic.json` (digest `2f4f6ad5245b01b3`, unit_share 0.5, vector on); `without-semantic-u75` = `eval/k8s-zh/candidates/vector-without-semantic-u75.json` (digest `63aae4a0f5bb9b9c`, unit_share 0.75, vector on); `searched-vector` = `eval/k8s-zh/search/vector-best.json` (digest `5c0a44186660a9d8`, unit_share 0.75, vector on)

Held-out half: these are the numbers to report. Nothing is to be chosen from them.

NDCG@10 is the objective; MRR, Hit@1, Hit@10 and P@10 are tripwires. ties@1 counts questions whose first place was shared and then broken by path. W/T/L compares each system's NDCG@10 question by question with the configured weights at unit_share 0.5: on a few dozen questions, a gap in the means that rests on two or three questions is not a finding. p is a two-sided sign test on the wins and losses, ties left out; with many rows, some small p values are expected by chance.

| system | unit_share | NDCG@10 | MRR | Hit@1 | Hit@10 | P@10 | ties@1 | W/T/L | p |
|---|---|---|---|---|---|---|---|---|---|
| file_name | – | 0.188 | 0.211 | 0.133 | 0.387 | 0.047 | 96/150 | 7/16/127 | < 0.001 |
| file_path | – | 0.039 | 0.055 | 0.020 | 0.107 | 0.012 | 97/150 | 0/10/140 | < 0.001 |
| section | 0.5 | 0.641 | 0.722 | 0.647 | 0.900 | 0.140 | 10/150 | 25/44/81 | < 0.001 |
| section | 0.75 | 0.635 | 0.712 | 0.633 | 0.893 | 0.140 | 9/150 | 23/42/85 | < 0.001 |
| section | 1 | 0.600 | 0.663 | 0.573 | 0.873 | 0.134 | 27/150 | 20/37/93 | < 0.001 |
| fts | 0.5 | 0.587 | 0.631 | 0.487 | 0.873 | 0.139 | 8/150 | 14/46/90 | < 0.001 |
| fts | 0.75 | 0.617 | 0.656 | 0.500 | 0.907 | 0.147 | 10/150 | 22/45/83 | < 0.001 |
| fts | 1 | 0.618 | 0.666 | 0.500 | 0.900 | 0.146 | 18/150 | 25/46/79 | < 0.001 |
| vector | – | 0.690 | 0.752 | 0.667 | 0.920 | 0.147 | 1/150 | 36/38/76 | < 0.001 |
| rrf | 0.5 | 0.535 | 0.575 | 0.427 | 0.847 | 0.132 | 1/150 | 17/38/95 | < 0.001 |
| rrf | 0.75 | 0.534 | 0.569 | 0.420 | 0.840 | 0.133 | 2/150 | 18/39/93 | < 0.001 |
| rrf | 1 | 0.526 | 0.553 | 0.400 | 0.853 | 0.133 | 0/150 | 18/32/100 | < 0.001 |
| weights | 0.5 | 0.746 | 0.817 | 0.747 | 0.933 | 0.162 | 1/150 | – | – |
| weights | 0.75 | 0.758 | 0.827 | 0.760 | 0.940 | 0.164 | 1/150 | 34/94/22 | 0.14 |
| weights | 1 | 0.743 | 0.792 | 0.700 | 0.940 | 0.165 | 2/150 | 41/72/37 | 0.73 |
| weights+vector | 0.5 | 0.740 | 0.795 | 0.727 | 0.933 | 0.159 | 0/150 | 43/49/58 | 0.16 |
| weights+vector | 0.75 | 0.735 | 0.791 | 0.720 | 0.927 | 0.157 | 0/150 | 42/47/61 | 0.08 |
| weights+vector | 1 | 0.731 | 0.783 | 0.707 | 0.927 | 0.158 | 0/150 | 42/46/62 | 0.06 |
| weights:searched-vector | – | 0.779 | 0.832 | 0.753 | 0.960 | 0.169 | 0/150 | 48/70/32 | 0.09 |
| weights:without-semantic | – | 0.781 | 0.835 | 0.773 | 0.960 | 0.169 | 0/150 | 51/63/36 | 0.13 |
| weights:without-semantic-u75 | – | 0.775 | 0.826 | 0.760 | 0.960 | 0.168 | 0/150 | 50/64/36 | 0.16 |

## Rank fusion over chosen paths

Each row fuses only the paths it names (segmenter jieba); W/T/L and p compare it with the configured weights, as above.

| paths | unit_share | NDCG@10 | MRR | Hit@1 | Hit@10 | P@10 | W/T/L | p |
|---|---|---|---|---|---|---|---|---|
| section+fts | 0.5 | 0.698 | 0.753 | 0.647 | 0.927 | 0.159 | 36/61/53 | 0.09 |
| section+fts | 0.75 | 0.721 | 0.771 | 0.680 | 0.933 | 0.163 | 42/60/48 | 0.60 |
| section+fts | 1 | 0.717 | 0.774 | 0.687 | 0.933 | 0.162 | 43/60/47 | 0.75 |
| section+fts+vector | 0.5 | 0.739 | 0.786 | 0.687 | 0.953 | 0.167 | 48/57/45 | 0.84 |
| section+fts+vector | 0.75 | 0.751 | 0.800 | 0.707 | 0.960 | 0.169 | 54/56/40 | 0.18 |
| section+fts+vector | 1 | 0.758 | 0.795 | 0.693 | 0.967 | 0.173 | 55/52/43 | 0.27 |

## Pairs compared

Each row compares two systems named before the run (segmenter jieba): W/T/L counts the questions on which the first scored a higher, equal or lower NDCG@10 than the second.

| first | second | NDCG@10 first | NDCG@10 second | W/T/L | p |
|---|---|---|---|---|---|
| weights:without-semantic | weights u=0.5 | 0.781 | 0.746 | 51/63/36 | 0.13 |
| weights u=0.75 | weights u=0.5 | 0.758 | 0.746 | 34/94/22 | 0.14 |
| weights+vector u=0.5 | weights u=0.5 | 0.740 | 0.746 | 43/49/58 | 0.16 |
| weights:without-semantic-u75 | weights:without-semantic | 0.775 | 0.781 | 15/109/26 | 0.12 |
| weights:searched-vector | weights:without-semantic | 0.779 | 0.781 | 35/83/32 | 0.81 |
| rrf:section+fts+vector u=1 | rrf:section+fts u=1 | 0.758 | 0.717 | 62/59/29 | < 0.001 |
| weights u=0.5 | rrf u=0.5 | 0.746 | 0.535 | 95/38/17 | < 0.001 |
| weights-section u=0.5 | weights u=0.5 | 0.641 | 0.746 | 17/56/77 | < 0.001 |
| weights-fts u=0.5 | weights u=0.5 | 0.635 | 0.746 | 20/51/79 | < 0.001 |

## Ablation (unit_share 0.5)

Each row switches one component off and keeps everything else. A path is switched off by taking out its rates, so a file that only it found leaves the candidates; the other weights are not rescaled. A profile is dropped from the max-merge. W/T/L counts the questions on which the system without the component scored a higher, equal or lower NDCG@10 than the system it was taken from: its losses are the questions the component helped, listed under "worse without".

| system | switched off | kind | NDCG@10 with | NDCG@10 without | change | W/T/L | p | worse without | better without |
|---|---|---|---|---|---|---|---|---|---|
| weights | file_name | path | 0.746 | 0.727 | -0.020 | 26/95/29 | 0.79 | q263, q269, q271, q272, q273, q274, q276, q282, q288, q293, q309, q312, q317, q323, q330, q336, q337, q354, q361, q373, q374, q378, q381, q383, q387, q393, q398, q399, q401 | q261, q265, q267, q268, q275, q280, q284, q285, q286, q291, q292, q304, q324, q328, q331, q335, q340, q341, q345, q349, q356, q380, q382, q391, q396, q410 |
| weights | file_path | path | 0.746 | 0.746 | -0.001 | 9/133/8 | 1.00 | q265, q331, q339, q349, q365, q395, q396, q398 | q271, q275, q280, q326, q374, q378, q380, q387, q391 |
| weights | section | path | 0.746 | 0.641 | -0.105 | 17/56/77 | < 0.001 | q261, q262, q263, q265, q266, q267, q268, q270, q271, q272, q273, q279, q280, q282, q284, q285, q286, q287, q288, q292, q293, q296, q297, q298, q300, q303, q305, q307, q309, q312, q315, q317, q321, q323, q326, q327, q332, q335, q337, q338, q340, q341, q345, q348, q349, q351, q353, q354, q356, q360, q361, q362, q364, q365, q371, q373, q374, q376, q378, q380, q381, q382, q383, q384, q385, q386, q387, q392, q394, q395, q396, q401, q402, q403, q404, q409, q410 | q274, q277, q289, q291, q311, q324, q328, q331, q336, q339, q342, q350, q372, q391, q398, q399, q407 |
| weights | fts | path | 0.746 | 0.635 | -0.111 | 20/51/79 | < 0.001 | q261, q262, q263, q264, q267, q268, q272, q274, q275, q276, q277, q284, q285, q287, q289, q291, q292, q297, q298, q299, q300, q303, q304, q305, q307, q311, q312, q313, q315, q317, q319, q322, q324, q328, q331, q332, q333, q335, q336, q337, q338, q339, q341, q342, q344, q345, q346, q349, q350, q356, q359, q360, q361, q362, q363, q364, q365, q367, q369, q371, q373, q374, q376, q378, q382, q385, q386, q389, q390, q391, q395, q396, q398, q402, q404, q407, q408, q409, q410 | q265, q266, q273, q280, q286, q293, q296, q302, q309, q340, q343, q372, q380, q381, q384, q394, q399, q400, q401, q403 |
| weights | balanced | profile | 0.746 | 0.746 | +0.000 | 0/150/0 | 1.00 | – | – |
| weights | multi | profile | 0.746 | 0.746 | +0.000 | 0/150/0 | 1.00 | – | – |
| weights | precise | profile | 0.746 | 0.743 | -0.003 | 10/132/8 | 0.81 | q272, q276, q312, q354, q361, q373, q374, q401 | q261, q275, q279, q284, q285, q291, q316, q324, q326, q378 |
| weights | semantic | profile | 0.746 | 0.746 | +0.000 | 0/150/0 | 1.00 | – | – |
| weights+vector | file_name | path | 0.740 | 0.736 | -0.004 | 6/133/11 | 0.33 | q272, q274, q276, q293, q324, q326, q354, q372, q376, q381, q401 | q261, q264, q309, q331, q338, q383 |
| weights+vector | file_path | path | 0.740 | 0.742 | +0.002 | 1/146/3 | 0.62 | q331, q376, q380 | q396 |
| weights+vector | section | path | 0.740 | 0.719 | -0.022 | 6/107/37 | < 0.001 | q261, q262, q264, q265, q267, q276, q280, q286, q290, q293, q298, q301, q302, q320, q322, q326, q331, q338, q341, q343, q349, q353, q354, q355, q364, q372, q376, q378, q380, q381, q384, q390, q398, q401, q402, q409, q410 | q270, q274, q275, q311, q324, q387 |
| weights+vector | fts | path | 0.740 | 0.717 | -0.024 | 8/95/47 | < 0.001 | q261, q262, q263, q264, q265, q269, q271, q274, q276, q280, q284, q287, q290, q299, q300, q301, q302, q303, q307, q312, q313, q315, q320, q322, q324, q328, q333, q335, q337, q338, q341, q349, q353, q354, q363, q369, q376, q378, q381, q384, q390, q395, q398, q401, q402, q408, q410 | q275, q293, q311, q355, q360, q377, q380, q383 |
| weights+vector | vector | path | 0.740 | 0.746 | +0.006 | 58/49/43 | 0.16 | q261, q266, q267, q268, q270, q274, q275, q276, q279, q280, q283, q284, q286, q287, q292, q298, q302, q304, q309, q311, q316, q328, q331, q336, q342, q343, q349, q350, q351, q355, q358, q360, q374, q377, q380, q381, q383, q384, q391, q393, q395, q402, q403 | q262, q263, q264, q265, q269, q271, q272, q277, q282, q285, q289, q290, q291, q293, q296, q299, q300, q301, q312, q319, q320, q323, q324, q326, q332, q333, q335, q337, q338, q339, q341, q345, q352, q353, q354, q356, q359, q361, q362, q364, q365, q369, q371, q373, q376, q382, q386, q387, q390, q394, q396, q398, q399, q404, q407, q408, q409, q410 |
| weights+vector | balanced | profile | 0.740 | 0.740 | +0.000 | 0/150/0 | 1.00 | – | – |
| weights+vector | multi | profile | 0.740 | 0.740 | +0.000 | 0/150/0 | 1.00 | – | – |
| weights+vector | precise | profile | 0.740 | 0.740 | -0.001 | 1/145/4 | 0.38 | q269, q301, q322, q354 | q275 |
| weights+vector | semantic | profile | 0.740 | 0.781 | +0.041 | 60/73/17 | < 0.001 | q261, q263, q273, q274, q275, q280, q283, q284, q286, q302, q328, q355, q358, q381, q384, q391, q402 | q262, q264, q265, q266, q268, q269, q270, q271, q272, q276, q277, q282, q285, q290, q291, q292, q293, q296, q298, q299, q300, q301, q309, q313, q319, q320, q324, q326, q331, q332, q333, q336, q337, q338, q339, q340, q343, q350, q353, q356, q359, q361, q364, q365, q371, q373, q376, q378, q380, q383, q387, q390, q396, q398, q401, q404, q407, q408, q409, q410 |

## NDCG@10 by question type (unit_share 0.5)

| system | howto (30) | identifier (30) | paraphrase (30) | term (30) | troubleshoot (30) |
|---|---|---|---|---|---|
| file_name | 0.216 | 0.166 | 0.177 | 0.117 | 0.265 |
| file_path | 0.025 | 0.029 | 0.038 | 0.071 | 0.030 |
| section | 0.756 | 0.687 | 0.352 | 0.837 | 0.574 |
| fts | 0.709 | 0.643 | 0.299 | 0.694 | 0.588 |
| vector | 0.736 | 0.778 | 0.344 | 0.870 | 0.720 |
| rrf | 0.561 | 0.515 | 0.301 | 0.706 | 0.591 |
| weights | 0.813 | 0.816 | 0.464 | 0.886 | 0.753 |
| weights+vector | 0.823 | 0.825 | 0.395 | 0.901 | 0.759 |
| weights:searched-vector | 0.833 | 0.839 | 0.492 | 0.926 | 0.806 |
| weights:without-semantic | 0.850 | 0.856 | 0.453 | 0.936 | 0.811 |
| weights:without-semantic-u75 | 0.842 | 0.858 | 0.436 | 0.932 | 0.807 |
| weights-file_name | 0.825 | 0.803 | 0.423 | 0.869 | 0.713 |
| weights-file_path | 0.812 | 0.821 | 0.464 | 0.886 | 0.744 |
| weights-section | 0.746 | 0.666 | 0.360 | 0.729 | 0.705 |
| weights-fts | 0.733 | 0.642 | 0.361 | 0.850 | 0.588 |
| weights-balanced | 0.813 | 0.816 | 0.464 | 0.886 | 0.753 |
| weights-multi | 0.813 | 0.816 | 0.464 | 0.886 | 0.753 |
| weights-precise | 0.814 | 0.819 | 0.453 | 0.879 | 0.749 |
| weights-semantic | 0.813 | 0.816 | 0.464 | 0.886 | 0.753 |
| weights+vector-file_name | 0.810 | 0.825 | 0.393 | 0.902 | 0.753 |
| weights+vector-file_path | 0.823 | 0.825 | 0.395 | 0.909 | 0.758 |
| weights+vector-section | 0.777 | 0.802 | 0.380 | 0.885 | 0.749 |
| weights+vector-fts | 0.788 | 0.809 | 0.366 | 0.893 | 0.729 |
| weights+vector-vector | 0.813 | 0.816 | 0.464 | 0.886 | 0.753 |
| weights+vector-balanced | 0.823 | 0.825 | 0.395 | 0.901 | 0.759 |
| weights+vector-multi | 0.823 | 0.825 | 0.395 | 0.901 | 0.759 |
| weights+vector-precise | 0.822 | 0.824 | 0.395 | 0.900 | 0.759 |
| weights+vector-semantic | 0.850 | 0.856 | 0.453 | 0.936 | 0.811 |

## Per question (unit_share 0.5)

Rank of the first relevant page; – means no relevant page was retrieved at all.

| id | type | file_name | file_path | section | fts | vector | rrf | weights | weights+vector | weights:searched-vector | weights:without-semantic | weights:without-semantic-u75 | question |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| q261 | howto | 35 | – | 2 | 3 | 1 | 8 | 2 | 1 | 2 | 1 | 2 | 怎么在集群里启用动态资源分配（DRA），装好设备驱动并创建 DeviceClass？ |
| q262 | paraphrase | – | – | 1 | 6 | 8 | 10 | 1 | 8 | 1 | 4 | 5 | 想让几条准入规则在 API 服务器一启动就生效，而且谁都没法通过 API 把它们删掉或改掉，能做到吗？ |
| q263 | identifier | 1 | 3 | 1 | 2 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | PodGroup 的 spec.schedulingPolicy 里 basic 和 gang 两种策略怎么写，有什么区别？ |
| q264 | term | 5 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 巨页（HugePage）是什么，Pod 怎么申请使用巨页，有哪些限制？ |
| q265 | paraphrase | – | 2 | 1 | 1 | 15 | 1 | 1 | 10 | 4 | 7 | 7 | 公司有不少 Windows 程序，能不能和 Linux 程序放在同一个 Kubernetes 集群里管，有哪些做不到的？ |
| q266 | term | – | 185 | 1 | 3 | 1 | 5 | 1 | 1 | 1 | 1 | 1 | Kubernetes 的弃用策略是什么，一个 API 版本被标为弃用以后还会保留多久？ |
| q267 | identifier | – | – | 3 | 1 | 1 | 17 | 1 | 1 | 1 | 1 | 1 | 怎么用 KubeSchedulerConfiguration 文件给 kube-scheduler 配置多个调度模板（profiles），再让 Pod 用 schedulerName 选择？ |
| q268 | troubleshoot | 4 | – | 9 | 16 | 1 | 9 | 10 | 1 | 1 | 1 | 1 | 流量高峰时新扩出来的 Pod 总要 Pending 好一阵，等集群加完节点才跑起来，能不能提前留出空位？ |
| q269 | howto | 1 | – | 1 | 2 | 1 | 2 | 1 | 1 | 1 | 1 | 1 | 怎么用 StatefulSet 和无头 Service 在 Kubernetes 上部署一个 Cassandra 数据库集群？ |
| q270 | term | 3 | – | 1 | 2 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | DRA 里的可分区设备和可消耗容量是什么，分别解决什么问题？ |
| q271 | troubleshoot | 1 | – | 1 | 5 | 1 | 3 | 1 | 1 | 1 | 1 | 1 | 用 kubectl scale 手动改了 Deployment 的副本数，过一会儿又被改回去了，这是为什么？ |
| q272 | paraphrase | 1 | – | 5 | 2 | 5 | 3 | 1 | 5 | 2 | 3 | 3 | 电脑上装的 kubectl 比集群新了好几个版本，还能放心用吗？ |
| q273 | howto | 16 | – | 1 | 2 | 1 | 2 | 1 | 1 | 1 | 1 | 1 | 怎么用 kubeadm 搭一个允许节点使用交换内存的集群，节点上的 swap 和 kubelet 要怎么配置？ |
| q274 | troubleshoot | 15 | 13 | 6 | 2 | 6 | 1 | 4 | 6 | 3 | 2 | 3 | 滚动更新时旧 Pod 一进入终止状态，正在处理的连接就断了，怎么让它先把已有连接处理完？ |
| q275 | identifier | 5 | – | 6 | 1 | 1 | 1 | 4 | 1 | 2 | 1 | 1 | Kubernetes 集群的 DNS 插件现在推荐用 CoreDNS 吗，kubeadm 会默认把它装上吗？ |
| q276 | troubleshoot | 5 | – | 5 | 2 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | Windows 节点上的 Pod 里 ping 不通集群外的地址，是网络坏了吗？ |
| q277 | identifier | 94 | 23 | 1 | 1 | 1 | 2 | 1 | 1 | 1 | 1 | 1 | NodePort 和 LoadBalancer 类型的 Service 怎么用 externalTrafficPolicy: Local 保留客户端的源 IP？ |
| q278 | howto | 1 | – | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 怎么暂停一个 Deployment 的上线，趁暂停攒几处改动，再一次性恢复上线？ |
| q279 | term | 4 | – | 1 | 5 | 1 | 2 | 1 | 1 | 1 | 1 | 1 | cgroup 驱动是什么，cgroupfs 和 systemd 两种驱动有什么区别，为什么 kubelet 和容器运行时要用同一种？ |
| q280 | paraphrase | – | – | 1 | 13 | 1 | 27 | 3 | 1 | 2 | 1 | 1 | 管理集群里的对象，是直接敲命令、拿 YAML 文件去 create，还是用 apply 让系统自己对比改动，各有什么讲究？ |
| q281 | howto | – | – | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 怎么防止容器里的程序让节点自动加载一些不需要的内核模块？ |
| q282 | identifier | 2 | – | 1 | 12 | 5 | 1 | 1 | 4 | 2 | 2 | 2 | 怎么在节点上用 crictl pods、crictl ps 和 crictl logs 直接查看 Pod、容器和容器日志？ |
| q283 | paraphrase | 177 | 31 | 54 | 33 | 1 | 45 | 78 | 1 | 8 | 2 | 2 | 容器里的程序怎么知道自己的主机名、跑在哪个 Pod 里，以及集群里有哪些 Service？ |
| q284 | identifier | 3 | 2 | 3 | 2 | 1 | 1 | 3 | 1 | 1 | 1 | 1 | 启用 API 聚合层时，kube-apiserver 要配哪些参数，比如 --requestheader-client-ca-file 和 --proxy-client-cert-file？ |
| q285 | troubleshoot | 1 | – | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 装了一个准入 Webhook 以后，Webhook 服务一挂，集群里连 Pod 都创建不了，怎么避免？ |
| q286 | howto | – | – | 1 | 7 | 1 | 3 | 3 | 1 | 1 | 1 | 1 | 怎么让 Init 容器生成一个文件，再把文件里的值设成主容器的环境变量？ |
| q287 | term | – | – | 2 | 1 | 1 | 3 | 1 | 1 | 1 | 1 | 1 | Kubernetes 支持的几种身份认证机制各有什么风险，生产集群推荐用哪种？ |
| q288 | troubleshoot | 34 | – | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 在 kubelet 的配置目录里放了几个配置片段，结果有的设置没生效，多份配置是按什么顺序合并的？ |
| q289 | paraphrase | – | – | 36 | 5 | 33 | 63 | 7 | 25 | 26 | 22 | 21 | 清单文件按目录分了好几层，能不能一条 kubectl 命令就把整个目录树里的资源都创建出来？ |
| q290 | troubleshoot | 143 | 159 | 1 | 5 | 4 | 1 | 1 | 2 | 1 | 1 | 1 | 用同一个虚拟机模板克隆出几台机器装 kubeadm，结果安装失败，可能是什么原因？ |
| q291 | howto | 3 | – | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 怎么把一个已经在用的 PersistentVolume 的访问模式从 ReadWriteOnce 改成 ReadWriteOncePod？ |
| q292 | identifier | 53 | 154 | 3 | 5 | 1 | 3 | 2 | 1 | 1 | 1 | 1 | 用 kubeadm init 建集群时，怎么在 ClusterConfiguration 里用 extraArgs 给 kube-apiserver 加启动参数？ |
| q293 | paraphrase | 9 | 47 | 1 | 3 | 5 | 4 | 1 | 3 | 1 | 1 | 1 | 以前用 PodSecurityPolicy 写的那些限制，换成现在的 Pod 安全标准，各自落在哪一档？ |
| q294 | howto | 1 | – | 1 | 2 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 怎么部署 Kubernetes Dashboard，再通过 kubectl proxy 在浏览器里打开它？ |
| q295 | term | – | – | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 节点声明式特性是什么，节点上报的特性信息怎么帮控制面在混合版本的集群里做调度和校验？ |
| q296 | term | – | – | 1 | 1 | 1 | 5 | 1 | 1 | 1 | 1 | 1 | Kubernetes 里没有表示普通用户的对象，那普通用户和服务账号分别是怎么通过认证的？ |
| q297 | identifier | – | – | 6 | 1 | 1 | 11 | 1 | 1 | 1 | 1 | 1 | 怎么用 kubectl get nodes -o wide 查看每个节点用的是哪种容器运行时？ |
| q298 | term | – | – | 1 | 4 | 2 | 1 | 1 | 1 | 1 | 1 | 1 | Kubernetes 由哪些组件组成，控制平面和每个节点上分别运行着什么？ |
| q299 | paraphrase | – | – | 28 | 1 | 3 | 11 | 1 | 2 | 1 | 1 | 1 | 某个程序疯狂地请求 API 服务器，会不会把别人的请求都挤掉，Kubernetes 有什么保护？ |
| q300 | identifier | 3 | 11 | 1 | 4 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | Service 的 protocol 字段能填哪些协议，SCTP 和 UDP 都支持吗？ |
| q301 | term | – | – | 1 | 1 | 1 | 5 | 1 | 1 | 1 | 1 | 1 | 存储版本是什么，它和 API 版本有什么关系，为什么会影响静态加密？ |
| q302 | paraphrase | – | 53 | 6 | 33 | 6 | 7 | 11 | 5 | 5 | 6 | 6 | 同一个 Pod 里的边车容器想看到主容器的进程，还要给它发信号，能做到吗？ |
| q303 | howto | – | 156 | 1 | 2 | 1 | 5 | 1 | 1 | 1 | 1 | 1 | 怎么用 kubeadm 创建一个 IPv4/IPv6 双协议栈的集群？ |
| q304 | troubleshoot | 3 | 8 | 2 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | Job 里的程序遇到重试也没用的错误，以特定退出码退出，却还是一遍遍重试到 backoffLimit 用完，怎么让它立刻失败？ |
| q305 | term | – | – | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | Kubernetes 里有哪几种自动扩缩工作负载的方式，水平扩缩和垂直扩缩有什么区别？ |
| q306 | howto | – | – | 1 | 1 | 1 | 3 | 1 | 1 | 1 | 1 | 1 | 怎么向 Kubernetes 项目报告一个安全漏洞？ |
| q307 | identifier | 120 | 23 | 1 | 1 | 1 | 4 | 1 | 1 | 1 | 1 | 1 | 在 Pod 的 spec.resources 里怎么写 Pod 级别的 CPU 和内存请求与限制，和容器级别的设置同时存在时怎么算？ |
| q308 | paraphrase | – | 63 | – | 183 | 59 | 223 | 289 | 73 | 90 | 150 | 135 | 想限制某个 Pod 进出的网络带宽，Kubernetes 自己能做到吗？ |
| q309 | troubleshoot | 13 | 21 | 1 | 2 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 只给容器设了 CPU 限制、没设 CPU 请求，结果 Pod 占的请求量比预想的大，调度不上去，这是为什么？ |
| q310 | howto | – | – | 1 | 1 | 1 | 4 | 1 | 1 | 1 | 1 | 1 | 怎么用 Kustomize 的基准（base）和覆盖（overlay），让开发和生产环境共用一套清单、只改不同的部分？ |
| q311 | identifier | 14 | 4 | 2 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | kustomization.yaml 里的 secretGenerator 怎么写，才能从文件或字面值生成 Secret？ |
| q312 | term | 4 | 44 | 2 | 3 | 4 | 1 | 1 | 4 | 2 | 4 | 4 | Pod 安全性准入的 enforce、audit、warn 三种模式有什么区别，违反了策略分别会怎样？ |
| q313 | identifier | 3 | – | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 怎么在 securityContext 里用 appArmorProfile 字段给容器指定 AppArmor 配置文件？ |
| q314 | troubleshoot | 1 | – | 1 | 1 | 1 | 3 | 1 | 1 | 1 | 1 | 1 | 用 kubectl apply --server-side 更新对象时报冲突，说有些字段归别的管理器所有，该怎么处理？ |
| q315 | troubleshoot | 1 | – | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 一个修改型准入 Webhook 和集群里的某个控制器反复改同一个对象，对象被没完没了地更新，怎么查出并避免这种循环？ |
| q316 | term | – | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | CompositePodGroup 和它下面的子组之间是什么属主关系，创建时要按什么顺序？ |
| q317 | paraphrase | 4 | – | 7 | 6 | 1 | 3 | 1 | 1 | 1 | 1 | 1 | 一整组 Pod 要一起调度，节点上又没地方了，调度器会怎么挑别的 Pod 赶走，能不能尽量少赶几个？ |
| q318 | troubleshoot | 3 | 116 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 在 kubectl 的 -o jsonpath 里写正则表达式去匹配 Pod 名字，结果不行，是写法不对吗？ |
| q319 | paraphrase | – | 42 | 6 | 1 | 17 | 14 | 1 | 12 | 3 | 4 | 3 | 想把一个 Secret、一个 ConfigMap 和 Pod 自己的标签信息放进容器里的同一个目录，能做到吗？ |
| q320 | identifier | 1 | 37 | 1 | 1 | 35 | 1 | 1 | 2 | 1 | 1 | 1 | custom.metrics.k8s.io/v1beta2 API 返回的 MetricValue 里有哪些字段？ |
| q321 | howto | – | – | 1 | 2 | 2 | 2 | 1 | 1 | 1 | 1 | 1 | 怎么把自己写的调度器打包成 Deployment 跑在集群里，和默认调度器同时工作？ |
| q322 | howto | – | 45 | 1 | 1 | 1 | 3 | 1 | 1 | 1 | 1 | 1 | 节点上已经发布了 example.com/dongle 这样的扩展资源，Pod 里的容器要怎么申请使用它？ |
| q323 | troubleshoot | 30 | 151 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | kubeadm upgrade apply 中途失败了，集群停在升级到一半的状态，怎么恢复？ |
| q324 | paraphrase | 4 | 11 | 8 | 2 | 6 | 1 | 3 | 6 | 2 | 3 | 3 | Service 的流量能不能尽量留在客户端所在的可用区里，少走跨区网络？ |
| q325 | term | – | – | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 节点状态里的地址、状况、容量与可分配、信息这几部分各记录什么，kubelet 又是怎么用心跳上报节点状态的？ |
| q326 | identifier | 6 | 147 | 1 | 7 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | kubeadm reset 分成哪几个阶段，能不能只单独运行其中的 cleanup-node 阶段？ |
| q327 | paraphrase | 145 | – | 1 | 3 | 1 | 4 | 1 | 1 | 1 | 1 | 1 | kubelet 提供的 Pod 和容器资源用量指标，能不能不靠 cAdvisor，直接从容器运行时那里拿？ |
| q328 | term | – | – | 1 | 1 | 1 | 2 | 1 | 1 | 1 | 1 | 1 | 卷属性类（VolumeAttributesClass）是什么，它和存储类有什么不同，能用来改已有卷的哪些属性？ |
| q329 | howto | – | – | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 怎么用节点级日志代理或者边车容器，把集群里所有容器的日志集中收集起来？ |
| q330 | term | 3 | – | 2 | 2 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | PSI 压力阻塞信息指标是什么，里面的 some 和 full 有什么区别？ |
| q331 | troubleshoot | – | 3 | 2 | 2 | 1 | 3 | 2 | 1 | 3 | 1 | 1 | Pod 里写了调度组，可它引用的 PodGroup 还没创建，这个 Pod 会一直 Pending 吗？ |
| q332 | paraphrase | – | – | 20 | 6 | 5 | 3 | 4 | 5 | 3 | 4 | 4 | 想在对象上记一些构建版本号、负责人联系方式之类的信息，又不打算拿来筛选对象，该写在哪里？ |
| q333 | term | – | – | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 云控制器管理器是什么，它里面的节点控制器、路由控制器和服务控制器分别做什么？ |
| q334 | troubleshoot | 2 | 2 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 调用 Eviction API 驱逐 Pod 一直返回 429 Too Many Requests，驱逐卡住了，是什么原因？ |
| q335 | howto | 30 | – | 1 | 1 | 1 | 4 | 1 | 1 | 1 | 1 | 1 | 怎么用 kubectl set image 把 Deployment 里的应用更新到新镜像，再确认滚动更新已经完成？ |
| q336 | troubleshoot | 1 | – | 6 | 6 | 2 | 1 | 2 | 2 | 2 | 2 | 2 | 把 StatefulSet 的副本数改小了，Pod 却一个都没少，缩容为什么不生效？ |
| q337 | paraphrase | 104 | – | 3 | 1 | 1 | 9 | 1 | 1 | 1 | 1 | 1 | 同一个 Pod 里一个容器生成文件，另一个容器要读出来用，两个容器之间怎么传文件？ |
| q338 | identifier | 5 | – | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 容器 lifecycle 里的 postStart 和 preStop 回调怎么写，处理程序可以用 exec、httpGet 还是 sleep？ |
| q339 | term | – | 22 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 用户命名空间是什么，Pod 里的 UID 和 GID 是怎么映射到宿主机上的，对节点的文件系统有什么要求？ |
| q340 | term | 2 | – | 1 | 6 | 2 | 2 | 2 | 2 | 2 | 2 | 2 | 容器运行时接口（CRI）是什么，kubelet 和容器运行时之间是怎么通信的？ |
| q341 | howto | – | – | 1 | 3 | 3 | 2 | 1 | 1 | 1 | 1 | 1 | 怎么给 kube-apiserver 开启审计日志，并用审计策略决定记录哪些请求？ |
| q342 | identifier | 106 | 195 | 1 | 1 | 1 | 6 | 1 | 1 | 1 | 1 | 1 | kubelet 设备插件 API 的 v1beta1 版本和哪些 Kubernetes 版本兼容？ |
| q343 | paraphrase | – | – | 1 | 81 | 9 | 17 | 11 | 7 | 4 | 4 | 6 | 集群要扩到几千个节点，控制面、etcd 和各种插件分别要提前做哪些准备？ |
| q344 | identifier | – | 116 | 39 | 1 | 1 | 16 | 1 | 1 | 1 | 1 | 1 | 怎么用 kubectl get 的 --sort-by 把 Pod 按重启次数排序，或者把事件按创建时间排序？ |
| q345 | paraphrase | 2 | – | 1 | 3 | 3 | 2 | 1 | 2 | 2 | 2 | 2 | 觉得 Ingress 不够用，想按请求头分流、让不同团队各管各的路由规则，有更新的 API 可以用吗？ |
| q346 | howto | – | – | 2 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 怎么在集群里部署节点问题检测器，把节点上的内核问题报告成节点状况和事件？ |
| q347 | troubleshoot | 111 | 139 | 398 | 44 | – | 63 | 38 | 89 | 49 | 68 | 60 | kube-system 里有个名字带着节点名后缀的 Pod，用 kubectl delete 删掉以后马上又出现了，为什么删不掉？ |
| q348 | identifier | – | – | 1 | 3 | 1 | 2 | 1 | 1 | 1 | 1 | 1 | Kubernetes 各个组件的日志怎么用 -v 参数调详细级别，又怎么改成 JSON 格式输出？ |
| q349 | troubleshoot | 14 | 11 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | Pod 的 PodReadyToStartContainers 状况一直是 False，说明它卡在哪一步了？ |
| q350 | paraphrase | 4 | 2 | 4 | 1 | 1 | 1 | 2 | 1 | 1 | 1 | 1 | Windows 容器想用只读的根文件系统、给卷设访问权限，这些在 Windows 节点上都支持吗？ |
| q351 | term | – | – | 1 | 3 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 集群跨多个可用区运行时，控制面、节点和持久卷分别是怎么按区处理的？ |
| q352 | howto | – | – | 1 | 1 | 1 | 2 | 1 | 1 | 1 | 1 | 1 | 怎么写一个变更准入策略（MutatingAdmissionPolicy），在资源创建时自动给它加上标签？ |
| q353 | term | – | – | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 资源度量管道和完整度量管道有什么区别，什么情况下需要完整度量管道？ |
| q354 | identifier | 29 | 150 | 1 | 2 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | kubeadm upgrade apply 和 kubeadm upgrade node 各自分成哪些阶段？ |
| q355 | paraphrase | – | – | 13 | 91 | 3 | 61 | 40 | 5 | 7 | 8 | 8 | Pod 因为节点不够一直 Pending 时，能不能让集群自动加机器，闲下来再把多余的节点收掉？ |
| q356 | identifier | 1 | – | 1 | 1 | 1 | 3 | 1 | 1 | 1 | 1 | 1 | kube-state-metrics 的指标怎么用，比如用 kube_pod_status_ready 查出所有没就绪的 Pod？ |
| q357 | term | – | – | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | Kubernetes 的可观测性分哪几块，指标、日志和链路追踪分别有哪些常用工具？ |
| q358 | howto | – | – | 11 | 399 | 2 | 72 | 105 | 2 | 9 | 5 | 3 | 发现了 Kubernetes 本身的 bug（不是安全漏洞），该去哪里提交问题？ |
| q359 | paraphrase | 5 | 10 | 12 | 1 | 19 | 2 | 1 | 11 | 2 | 2 | 4 | 节点上的 Pod 访问某个 Service 时，能不能只连本节点上的后端 Pod，不跨节点转发？ |
| q360 | troubleshoot | – | – | 3 | 5 | 1 | 2 | 2 | 1 | 1 | 1 | 1 | 在容器的 args 里想引用环境变量，或者想用管道、重定向，结果命令没按预期执行，该怎么写？ |
| q361 | identifier | 3 | – | 1 | 1 | 1 | 2 | 1 | 1 | 1 | 1 | 1 | 加固 kube-scheduler 时，profiling 和 bind-address 这些设置应该怎么改，为什么？ |
| q362 | howto | 7 | 44 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 怎么只给某一个命名空间打上标签，让它强制执行 baseline 标准，同时对不符合 restricted 的 Pod 发出警告？ |
| q363 | troubleshoot | 100 | – | 62 | 1 | 2 | 13 | 1 | 1 | 1 | 1 | 1 | Pod 一直不调度，kubectl get 显示它的状态是 SchedulingGated，这是怎么回事，怎么让它开始调度？ |
| q364 | term | 64 | – | 1 | 2 | 1 | 3 | 1 | 1 | 1 | 1 | 1 | Node 鉴权模式是什么，它怎么限制 kubelet 只能读写和自己节点相关的对象？ |
| q365 | howto | 4 | 119 | 7 | 2 | 22 | 3 | 2 | 14 | 4 | 6 | 4 | 怎么用 kuberc 文件给 kubectl 定义命令别名，并让某些命令默认带上指定参数？ |
| q366 | paraphrase | 2 | 23 | 1 | 2 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 平时用惯了 docker run、docker ps、docker exec，换到 Kubernetes 以后对应的 kubectl 命令是什么？ |
| q367 | troubleshoot | 3 | – | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | Windows 上的 HostProcess 容器启动失败，报 failed to logon user: Access is denied，是什么原因？ |
| q368 | identifier | – | 189 | 1 | 1 | 1 | 5 | 1 | 1 | 1 | 1 | 1 | Kubernetes 的声明式 API 验证里，+k8s:required、+k8s:maxLength 这类标签分别表示什么校验规则？ |
| q369 | paraphrase | 4 | – | 3 | 1 | 5 | 3 | 1 | 3 | 2 | 3 | 3 | 通过 DRA 分配给 Pod 的设备坏了或者状态不健康，能从哪里看出来？ |
| q370 | term | 203 | – | 1 | 1 | 1 | 5 | 1 | 1 | 1 | 1 | 1 | 什么是 API 服务器旁路风险，静态 Pod、kubelet API、etcd 和容器运行时套接字为什么能绕开 API 服务器的管控？ |
| q371 | howto | – | – | 1 | 1 | 1 | 3 | 1 | 1 | 1 | 1 | 1 | 怎么用 Deployment 加 PersistentVolume 运行一个单实例的 MySQL 数据库？ |
| q372 | howto | 1 | – | 1 | 1 | 3 | 1 | 1 | 1 | 1 | 1 | 1 | 怎么用 kustomization 把 WordPress 和 MySQL 连同它们的持久卷一起部署到集群里？ |
| q373 | troubleshoot | 7 | – | 1 | 1 | 1 | 2 | 1 | 1 | 1 | 1 | 1 | 节点换成 containerd 以后，Pod 报 Incompatible CNI versions 或者 Failed to destroy network for sandbox，怎么解决？ |
| q374 | troubleshoot | 3 | – | 1 | 35 | 1 | 5 | 1 | 1 | 1 | 1 | 1 | 集群里的 Service 越建越多，Service 可用的 IP 快用完了，能不能不重建集群再加一段 IP？ |
| q375 | identifier | – | – | 1 | 1 | 1 | 14 | 1 | 1 | 1 | 1 | 1 | Kubernetes 的哪些特性对 Linux 内核版本有最低要求，比如 PSI 指标和某些 Pod sysctl 各要求哪个版本？ |
| q376 | term | 3 | 5 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | Job 的 Indexed 完成模式是什么，每个 Pod 怎么知道自己该处理第几份任务？ |
| q377 | identifier | – | – | 9 | 22 | 2 | 16 | 15 | 3 | 6 | 3 | 3 | 怎么用 securityContext.windowsOptions.runAsUserName 指定 Windows 容器以哪个用户身份运行？ |
| q378 | troubleshoot | 147 | 155 | 1 | 1 | 1 | 2 | 1 | 1 | 1 | 1 | 1 | kubeadm init 成功了，可 coredns 的 Pod 一直停在 Pending，这是为什么？ |
| q379 | paraphrase | – | – | – | 117 | 56 | 295 | 177 | 58 | 75 | 116 | 79 | 不登录到控制面所在的机器，能不能直接查看某个组件当前生效的启动参数和运行状态？ |
| q380 | term | 1 | 8 | 1 | 2 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 调度构建块 API 是什么，workloadbuilder 库怎么帮控制器从工作负载生成 PodGroup？ |
| q381 | howto | 120 | 23 | 1 | 3 | 1 | 3 | 2 | 1 | 1 | 1 | 1 | 怎么不重建 Pod，直接调整 Pod 级别的 CPU 和内存资源？ |
| q382 | paraphrase | – | – | 6 | 11 | 65 | 14 | 8 | 40 | 19 | 18 | 21 | 一个请求发到 API 服务器以后，要依次过哪几道关，才能真正改动集群里的对象？ |
| q383 | paraphrase | 10 | – | 6 | 10 | 3 | 5 | 3 | 3 | 2 | 1 | 3 | Pod 申请了 DRA 设备以后，从调度到容器真正拿到设备，中间调度器和 kubelet 各做了什么？ |
| q384 | identifier | – | – | 1 | 2 | 2 | 2 | 1 | 1 | 1 | 1 | 1 | 审计日志里的 authorization.k8s.io/decision 和 pod-security.kubernetes.io/audit-violations 注解分别记录什么？ |
| q385 | term | – | – | 1 | 2 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 临时容器是什么，它和普通容器有什么不同，为什么不能用它来跑应用？ |
| q386 | identifier | – | – | 1 | 2 | 1 | 2 | 1 | 1 | 1 | 1 | 1 | 投射卷里的 serviceAccountToken 来源怎么写，audience 和 expirationSeconds 分别是做什么的？ |
| q387 | paraphrase | 7 | – | 5 | 18 | 7 | 6 | 5 | 7 | 4 | 7 | 6 | 要在整个集群推行 Pod 安全标准，推荐怎么一步步来，才不会一下子把现有的应用都拦掉？ |
| q388 | paraphrase | 1 | – | 1 | 3 | 2 | 1 | 1 | 1 | 1 | 1 | 1 | 集群里装了 DRA 驱动，日常维护、升级驱动和腾空节点时要注意什么？ |
| q389 | troubleshoot | 11 | 187 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 给 CRD 写的 CEL 校验规则被 API 服务器拒绝，说估算的成本超过了限制，该怎么改？ |
| q390 | howto | 5 | – | 1 | 1 | 3 | 1 | 1 | 2 | 1 | 1 | 1 | 怎么配置 CoreDNS，让公司内部的某个域名转发到指定的 DNS 服务器去解析？ |
| q391 | howto | – | 41 | 3 | 1 | 1 | 17 | 2 | 1 | 3 | 2 | 1 | 怎么给 Pod 配一个 emptyDir 卷，让容器重启以后写进去的文件还在？ |
| q392 | term | – | – | 1 | 2 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 云原生安全把应用的生命周期分成哪几个阶段，每个阶段主要防什么？ |
| q393 | troubleshoot | 1 | – | 4 | 3 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 删除一个对象以后它一直停在 Terminating，元数据里还挂着 finalizers，这是怎么回事？ |
| q394 | identifier | – | – | 1 | 4 | 4 | 6 | 2 | 4 | 2 | 4 | 4 | Kubernetes 官方支持哪些语言的客户端库，比如 Go 的 client-go 和 Python 的客户端库？ |
| q395 | howto | – | 46 | 3 | 1 | 2 | 2 | 1 | 1 | 1 | 1 | 1 | 怎么把一个 OCI 镜像里的内容当作只读卷挂进 Pod 里使用？ |
| q396 | term | 3 | 2 | 1 | 4 | 2 | 1 | 1 | 2 | 1 | 1 | 1 | Windows 容器的网络有哪几种网络模式，Windows 节点上的 Service 和网络有哪些限制？ |
| q397 | term | 37 | – | 1 | 1 | 1 | 3 | 1 | 1 | 1 | 1 | 1 | kubelet 的同步循环是怎么工作的，pod worker 和 SyncPod 各负责什么？ |
| q398 | identifier | 84 | 3 | 4 | 1 | 4 | 2 | 2 | 3 | 3 | 3 | 3 | 有哪些环境变量会影响 kubectl 的行为，比如 KUBECONFIG 和 KUBECTL_PORT_FORWARD_WEBSOCKETS？ |
| q399 | troubleshoot | 1 | – | 6 | 16 | 4 | 1 | 3 | 4 | 1 | 4 | 3 | 手动创建的几个 Pod 刚建好就被删掉了，集群里正好有个 ReplicaSet 的选择算符能匹配它们的标签，两者有关系吗？ |
| q400 | identifier | – | – | 1 | 1 | 1 | 3 | 1 | 1 | 1 | 1 | 1 | Kubernetes 内置了哪些证书签名者，kubernetes.io/kube-apiserver-client 和 kubernetes.io/kubelet-serving 分别签发什么证书？ |
| q401 | paraphrase | 1 | – | 1 | 18 | 2 | 3 | 1 | 1 | 1 | 1 | 1 | Secret 怎么用才更安全，比如怎么做到只让 Pod 里真正需要它的那个容器读到？ |
| q402 | identifier | – | – | 1 | 3 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | kubelet 会自动给节点打上哪些标签，比如 kubernetes.io/hostname 和 topology.kubernetes.io/zone？ |
| q403 | term | – | – | 2 | 50 | 1 | 14 | 9 | 1 | 1 | 1 | 1 | Kubernetes 集群里要用到哪些证书，哪些组件用服务器证书、哪些用客户端证书？ |
| q404 | howto | 1 | 1 | 1 | 2 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 怎么通过设备插件让 Pod 申请 GPU，集群里有不同型号的 GPU 时又怎么指定用哪种？ |
| q405 | paraphrase | – | – | 45 | 84 | 24 | 36 | 43 | 23 | 12 | 18 | 17 | 不想自己搭建和维护集群，有哪些经过认证的现成云上方案可以直接用？ |
| q406 | howto | 1 | – | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 怎么调用 kubelet 的 Checkpoint API，给正在运行的容器做一个检查点？ |
| q407 | troubleshoot | – | – | 180 | 1 | 26 | 120 | 2 | 11 | 3 | 3 | 3 | kubelet 加了 --cloud-provider=external 以后，新节点一直带着 node.cloudprovider.kubernetes.io/uninitialized 污点，普通 Pod 调度不上去，为什么？ |
| q408 | troubleshoot | – | – | 121 | 1 | 2 | 43 | 1 | 2 | 1 | 1 | 1 | 删除一个 LoadBalancer 类型的 Service，它却在删除中停了好一会儿，元数据里挂着 service.kubernetes.io/load-balancer-cleanup，这是在等什么？ |
| q409 | howto | – | – | 1 | 2 | 4 | 10 | 1 | 3 | 1 | 1 | 2 | CRD 要同时提供 v1beta1 和 v1 两个版本，新旧版本的对象之间怎么转换？ |
| q410 | troubleshoot | – | – | 4 | 4 | 8 | 2 | 3 | 6 | 2 | 3 | 4 | 在 kube-apiserver 上打开了某个特性门控，可这个功能还是没生效，还漏了什么？ |
