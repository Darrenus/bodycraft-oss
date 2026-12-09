# Evaluation: heldout half

- date: 2026-12-09
- labels: `eval/k8s-zh/questions.md`, digest `9f208330da0918a0`; 100 questions in this half
- subset: only the questions added after `split-3.json`; the rest of this half is left out
- split: `eval/k8s-zh/split-4.json`, seed 20261210; extends `split-3.json` (digest `33144393e78bc606`)
- index: `data/k8s-zh.db`, 1697 files
- weights: `config/strategy_weights.json`, digest `68304e49e44b5c6d`; configured unit_share 0.5, segmenter jieba
- vectors: `BAAI/bge-small-zh-v1.5@7999e1d3359715c523056ef9478215996d62a620`, 17574 chunks, top 100 files per question; question form instruction
- other weights: `searched-vector` = `eval/k8s-zh/search/vector-best.json` (digest `5c0a44186660a9d8`, unit_share 0.75, vector on)

Held-out half: these are the numbers to report. Nothing is to be chosen from them.

NDCG@10 is the objective; MRR, Hit@1, Hit@10 and P@10 are tripwires. ties@1 counts questions whose first place was shared and then broken by path. W/T/L compares each system's NDCG@10 question by question with the configured weights at unit_share 0.5: on a few dozen questions, a gap in the means that rests on two or three questions is not a finding. p is a two-sided sign test on the wins and losses, ties left out; with many rows, some small p values are expected by chance.

| system | unit_share | NDCG@10 | MRR | Hit@1 | Hit@10 | P@10 | ties@1 | W/T/L | p |
|---|---|---|---|---|---|---|---|---|---|
| file_name | – | 0.169 | 0.230 | 0.150 | 0.360 | 0.044 | 63/100 | 5/10/85 | < 0.001 |
| file_path | – | 0.031 | 0.046 | 0.030 | 0.070 | 0.012 | 70/100 | 3/4/93 | < 0.001 |
| section | 0.5 | 0.541 | 0.649 | 0.530 | 0.840 | 0.141 | 9/100 | 21/20/59 | < 0.001 |
| section | 0.75 | 0.528 | 0.621 | 0.490 | 0.850 | 0.140 | 9/100 | 18/21/61 | < 0.001 |
| section | 1 | 0.525 | 0.615 | 0.500 | 0.850 | 0.146 | 21/100 | 22/19/59 | < 0.001 |
| fts | 0.5 | 0.556 | 0.650 | 0.520 | 0.880 | 0.151 | 2/100 | 13/28/59 | < 0.001 |
| fts | 0.75 | 0.583 | 0.680 | 0.560 | 0.910 | 0.155 | 2/100 | 17/26/57 | < 0.001 |
| fts | 1 | 0.566 | 0.664 | 0.510 | 0.910 | 0.154 | 11/100 | 18/22/60 | < 0.001 |
| vector | – | 0.630 | 0.713 | 0.580 | 0.930 | 0.168 | 0/100 | 35/14/51 | 0.11 |
| rrf | 0.5 | 0.469 | 0.570 | 0.440 | 0.860 | 0.137 | 0/100 | 16/15/69 | < 0.001 |
| rrf | 0.75 | 0.465 | 0.573 | 0.440 | 0.830 | 0.131 | 0/100 | 18/14/68 | < 0.001 |
| rrf | 1 | 0.463 | 0.566 | 0.440 | 0.810 | 0.134 | 1/100 | 18/16/66 | < 0.001 |
| weights | 0.5 | 0.685 | 0.778 | 0.690 | 0.960 | 0.180 | 1/100 | – | – |
| weights | 0.75 | 0.706 | 0.800 | 0.700 | 0.970 | 0.185 | 2/100 | 36/51/13 | 0.001 |
| weights | 1 | 0.704 | 0.807 | 0.710 | 0.970 | 0.184 | 3/100 | 31/42/27 | 0.69 |
| weights+vector | 0.5 | 0.699 | 0.798 | 0.720 | 0.960 | 0.179 | 0/100 | 45/22/33 | 0.21 |
| weights+vector | 0.75 | 0.700 | 0.802 | 0.720 | 0.960 | 0.180 | 0/100 | 44/24/32 | 0.21 |
| weights+vector | 1 | 0.706 | 0.807 | 0.720 | 0.960 | 0.184 | 0/100 | 45/23/32 | 0.17 |
| weights:searched-vector | – | 0.753 | 0.855 | 0.790 | 0.980 | 0.189 | 0/100 | 49/38/13 | < 0.001 |

## Rank fusion over chosen paths

Each row fuses only the paths it names (segmenter jieba); W/T/L and p compare it with the configured weights, as above.

| paths | unit_share | NDCG@10 | MRR | Hit@1 | Hit@10 | P@10 | W/T/L | p |
|---|---|---|---|---|---|---|---|---|
| section+fts | 0.5 | 0.629 | 0.748 | 0.650 | 0.930 | 0.168 | 28/29/43 | 0.10 |
| section+fts | 0.75 | 0.641 | 0.748 | 0.640 | 0.930 | 0.173 | 31/31/38 | 0.47 |
| section+fts | 1 | 0.634 | 0.719 | 0.600 | 0.930 | 0.177 | 32/25/43 | 0.25 |
| section+fts+vector | 0.5 | 0.712 | 0.826 | 0.750 | 0.960 | 0.183 | 47/28/25 | 0.01 |
| section+fts+vector | 0.75 | 0.719 | 0.825 | 0.750 | 0.960 | 0.188 | 47/30/23 | 0.006 |
| section+fts+vector | 1 | 0.730 | 0.821 | 0.740 | 0.970 | 0.189 | 47/31/22 | 0.004 |

## Pairs compared

Each row compares two systems named before the run (segmenter jieba): W/T/L counts the questions on which the first scored a higher, equal or lower NDCG@10 than the second.

| first | second | NDCG@10 first | NDCG@10 second | W/T/L | p |
|---|---|---|---|---|---|
| weights+vector u=0.5 | weights u=0.5 | 0.699 | 0.685 | 45/22/33 | 0.21 |
| weights+vector-semantic u=0.5 | weights+vector u=0.5 | 0.752 | 0.699 | 42/42/16 | < 0.001 |
| weights:searched-vector | weights+vector u=0.5 | 0.753 | 0.699 | 45/30/25 | 0.02 |
| rrf:section+fts+vector u=1 | rrf:section+fts u=1 | 0.730 | 0.634 | 62/27/11 | < 0.001 |
| weights u=0.5 | rrf u=0.5 | 0.685 | 0.469 | 69/15/16 | < 0.001 |
| weights-section u=0.5 | weights u=0.5 | 0.597 | 0.685 | 20/32/48 | < 0.001 |
| weights-fts u=0.5 | weights u=0.5 | 0.550 | 0.685 | 18/26/56 | < 0.001 |

## Ablation (unit_share 0.5)

Each row switches one component off and keeps everything else. A path is switched off by taking out its rates, so a file that only it found leaves the candidates; the other weights are not rescaled. A profile is dropped from the max-merge. W/T/L counts the questions on which the system without the component scored a higher, equal or lower NDCG@10 than the system it was taken from: its losses are the questions the component helped, listed under "worse without".

| system | switched off | kind | NDCG@10 with | NDCG@10 without | change | W/T/L | p | worse without | better without |
|---|---|---|---|---|---|---|---|---|---|
| weights | file_name | path | 0.685 | 0.659 | -0.026 | 12/61/27 | 0.02 | q161, q162, q163, q165, q167, q168, q170, q173, q183, q188, q195, q203, q204, q205, q217, q222, q224, q226, q228, q230, q232, q235, q239, q243, q246, q256, q258 | q169, q175, q181, q185, q194, q208, q216, q218, q219, q221, q237, q247 |
| weights | file_path | path | 0.685 | 0.677 | -0.008 | 7/82/11 | 0.48 | q165, q167, q173, q187, q204, q208, q222, q223, q239, q246, q247 | q166, q175, q181, q183, q194, q234, q237 |
| weights | section | path | 0.685 | 0.597 | -0.089 | 20/32/48 | < 0.001 | q165, q167, q168, q169, q175, q179, q180, q183, q184, q187, q189, q190, q191, q192, q194, q195, q201, q202, q203, q204, q205, q206, q208, q209, q217, q219, q220, q221, q222, q224, q226, q227, q229, q230, q231, q232, q234, q235, q238, q239, q242, q245, q246, q247, q248, q251, q256, q259 | q161, q162, q164, q166, q170, q173, q181, q185, q186, q188, q200, q207, q215, q218, q223, q228, q237, q243, q257, q258 |
| weights | fts | path | 0.685 | 0.550 | -0.135 | 18/26/56 | < 0.001 | q161, q162, q164, q165, q166, q167, q169, q172, q173, q174, q175, q178, q179, q181, q182, q183, q184, q185, q186, q188, q189, q190, q192, q193, q194, q195, q196, q198, q201, q206, q207, q208, q210, q214, q215, q216, q218, q219, q221, q223, q224, q225, q226, q228, q230, q231, q235, q237, q238, q243, q246, q247, q252, q257, q258, q259 | q168, q170, q171, q187, q199, q204, q205, q209, q217, q220, q222, q229, q232, q236, q239, q245, q248, q251 |
| weights | balanced | profile | 0.685 | 0.685 | +0.000 | 0/100/0 | 1.00 | – | – |
| weights | multi | profile | 0.685 | 0.685 | +0.000 | 0/100/0 | 1.00 | – | – |
| weights | precise | profile | 0.685 | 0.679 | -0.006 | 10/79/11 | 1.00 | q165, q168, q173, q188, q205, q222, q224, q230, q239, q243, q256 | q167, q169, q175, q181, q185, q187, q204, q208, q218, q223 |
| weights | semantic | profile | 0.685 | 0.685 | +0.000 | 0/100/0 | 1.00 | – | – |
| weights+vector | file_name | path | 0.699 | 0.693 | -0.005 | 5/86/9 | 0.42 | q168, q170, q197, q199, q204, q205, q235, q239, q256 | q175, q186, q200, q221, q251 |
| weights+vector | file_path | path | 0.699 | 0.699 | +0.001 | 3/95/2 | 1.00 | q170, q188 | q166, q175, q256 |
| weights+vector | section | path | 0.699 | 0.683 | -0.016 | 9/63/28 | 0.003 | q164, q168, q170, q183, q185, q186, q188, q189, q192, q197, q199, q202, q203, q204, q205, q207, q218, q220, q224, q234, q241, q242, q245, q246, q248, q251, q254, q258 | q165, q166, q167, q173, q184, q200, q225, q243, q256 |
| weights+vector | fts | path | 0.699 | 0.676 | -0.022 | 13/52/35 | 0.002 | q162, q164, q166, q168, q170, q172, q174, q175, q178, q180, q181, q183, q185, q186, q188, q190, q192, q198, q201, q202, q204, q207, q216, q218, q219, q220, q226, q230, q235, q243, q246, q247, q248, q252, q258 | q165, q167, q171, q173, q179, q184, q195, q199, q205, q221, q240, q251, q256 |
| weights+vector | vector | path | 0.699 | 0.685 | -0.013 | 33/22/45 | 0.21 | q161, q162, q165, q166, q167, q168, q170, q171, q173, q174, q175, q181, q182, q183, q184, q187, q188, q190, q194, q197, q199, q200, q202, q203, q204, q215, q216, q217, q219, q221, q223, q225, q228, q229, q234, q235, q238, q240, q245, q246, q247, q248, q251, q255, q257 | q163, q164, q169, q172, q179, q180, q185, q186, q189, q192, q195, q201, q205, q206, q207, q209, q220, q222, q224, q226, q230, q231, q232, q236, q237, q239, q242, q243, q249, q252, q256, q258, q259 |
| weights+vector | balanced | profile | 0.699 | 0.699 | +0.000 | 0/100/0 | 1.00 | – | – |
| weights+vector | multi | profile | 0.699 | 0.699 | +0.000 | 0/100/0 | 1.00 | – | – |
| weights+vector | precise | profile | 0.699 | 0.699 | +0.000 | 0/100/0 | 1.00 | – | – |
| weights+vector | semantic | profile | 0.699 | 0.752 | +0.054 | 42/42/16 | < 0.001 | q162, q166, q167, q170, q174, q179, q188, q194, q197, q200, q217, q225, q229, q232, q245, q251 | q161, q163, q164, q165, q168, q169, q171, q172, q173, q182, q183, q185, q186, q189, q192, q195, q201, q203, q204, q205, q206, q207, q209, q216, q218, q219, q220, q224, q226, q230, q231, q236, q239, q240, q243, q247, q248, q249, q252, q256, q258, q259 |

## NDCG@10 by question type (unit_share 0.5)

| system | howto (20) | identifier (20) | paraphrase (20) | term (20) | troubleshoot (20) |
|---|---|---|---|---|---|
| file_name | 0.102 | 0.246 | 0.121 | 0.221 | 0.155 |
| file_path | 0.000 | 0.000 | 0.061 | 0.000 | 0.096 |
| section | 0.500 | 0.602 | 0.267 | 0.732 | 0.603 |
| fts | 0.419 | 0.723 | 0.386 | 0.705 | 0.548 |
| vector | 0.649 | 0.740 | 0.440 | 0.735 | 0.584 |
| rrf | 0.402 | 0.480 | 0.448 | 0.542 | 0.472 |
| weights | 0.594 | 0.803 | 0.487 | 0.812 | 0.730 |
| weights+vector | 0.685 | 0.806 | 0.514 | 0.804 | 0.684 |
| weights:searched-vector | 0.703 | 0.848 | 0.572 | 0.837 | 0.802 |
| weights-file_name | 0.568 | 0.781 | 0.450 | 0.785 | 0.710 |
| weights-file_path | 0.591 | 0.803 | 0.471 | 0.813 | 0.706 |
| weights-section | 0.470 | 0.742 | 0.451 | 0.727 | 0.594 |
| weights-fts | 0.510 | 0.614 | 0.284 | 0.725 | 0.618 |
| weights-balanced | 0.594 | 0.803 | 0.487 | 0.812 | 0.730 |
| weights-multi | 0.594 | 0.803 | 0.487 | 0.812 | 0.730 |
| weights-precise | 0.583 | 0.797 | 0.480 | 0.801 | 0.734 |
| weights-semantic | 0.594 | 0.803 | 0.487 | 0.812 | 0.730 |
| weights+vector-file_name | 0.689 | 0.794 | 0.505 | 0.797 | 0.681 |
| weights+vector-file_path | 0.685 | 0.806 | 0.514 | 0.805 | 0.686 |
| weights+vector-section | 0.675 | 0.800 | 0.484 | 0.785 | 0.672 |
| weights+vector-fts | 0.673 | 0.789 | 0.483 | 0.766 | 0.668 |
| weights+vector-vector | 0.594 | 0.803 | 0.487 | 0.812 | 0.730 |
| weights+vector-balanced | 0.685 | 0.806 | 0.514 | 0.804 | 0.684 |
| weights+vector-multi | 0.685 | 0.806 | 0.514 | 0.804 | 0.684 |
| weights+vector-precise | 0.685 | 0.806 | 0.514 | 0.804 | 0.684 |
| weights+vector-semantic | 0.744 | 0.831 | 0.576 | 0.846 | 0.764 |

## Per question (unit_share 0.5)

Rank of the first relevant page; – means no relevant page was retrieved at all.

| id | type | file_name | file_path | section | fts | vector | rrf | weights | weights+vector | weights:searched-vector | question |
|---|---|---|---|---|---|---|---|---|---|---|---|
| q161 | term | 1 | – | 3 | 1 | 1 | 1 | 1 | 1 | 1 | kube-scheduler 是怎么给一个新 Pod 挑选节点的，过滤和打分两步分别做什么？ |
| q162 | paraphrase | 2 | 185 | 53 | 2 | 1 | 1 | 1 | 1 | 1 | 写一个和集群打交道的程序，怎么在运行时知道这个集群支持哪些资源类型和 API 版本？ |
| q163 | troubleshoot | 2 | – | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 更新了 DaemonSet 的 Pod 模板，滚动更新却卡住了，有些节点上一直还是旧版本的 Pod，怎么排查？ |
| q164 | howto | 56 | – | 3 | 1 | 6 | 5 | 2 | 4 | 2 | 不给 Service 开 NodePort 或 LoadBalancer，怎么借助 API 服务器的代理从集群外访问它？ |
| q165 | identifier | 2 | 146 | 2 | 2 | 1 | 2 | 2 | 1 | 2 | kubeadm 集群建好以后想改 ClusterConfiguration 里的设置，kube-system 下的 kubeadm-config 这个 ConfigMap 怎么改，改完怎么让控制面组件生效？ |
| q166 | term | 8 | – | 2 | 1 | 1 | 5 | 1 | 1 | 1 | PodGroup 的干扰模式是什么，Pod 模式和 PodGroup 模式在抢占时有什么不同？ |
| q167 | howto | 55 | 18 | 10 | 8 | 1 | 2 | 5 | 1 | 3 | 怎么在一台节点上创建静态 Pod，让 kubelet 不经过 API 服务器直接管理它？ |
| q168 | paraphrase | 64 | – | 12 | 58 | 13 | 3 | 9 | 8 | 3 | 手上只有一台 Linux 机器，没有控制面，能不能只装 kubelet 和容器运行时就把容器跑起来？ |
| q169 | identifier | 2 | 292 | 2 | 1 | 1 | 1 | 1 | 1 | 1 | 怎么用 minikube start 在自己电脑上启动一个学习用的 Kubernetes 集群，再用 kubectl 确认它已经起来了？ |
| q170 | troubleshoot | 2 | 1 | 1 | 3 | 1 | 1 | 3 | 1 | 1 | 节点一直用 Docker Engine 做容器运行时，集群升级到 1.24 以后 kubelet 不能再直接用 Docker 了，这是怎么回事，该怎么迁移？ |
| q171 | troubleshoot | 1 | – | 1 | 1 | 3 | 3 | 1 | 1 | 1 | 提交的 PodGroup 一个 Pod 都没有被绑定，状态里的 PodGroupScheduled 状况是 False，这代表什么，为什么整组都不调度？ |
| q172 | identifier | 8 | – | 1 | 1 | 1 | 1 | 1 | 1 | 1 | metrics.k8s.io/v1beta1 里的 PodMetrics 和 NodeMetrics 对象有哪些字段，usage 和 window 分别表示什么？ |
| q173 | howto | 133 | 144 | 18 | 8 | 3 | 10 | 9 | 3 | 5 | 用 kubeadm 把节点加入集群时，怎么只执行加入流程里的某几个步骤（比如只跑预检），其余的自己来做？ |
| q174 | paraphrase | 70 | 13 | 20 | 1 | 1 | 1 | 1 | 1 | 1 | 节点要按计划关机维护，怎么让 kubelet 先给上面的 Pod 留出时间正常退出？ |
| q175 | howto | 1 | – | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 想用 Calico 来实现 NetworkPolicy，怎么在用 kubeadm 搭的本地集群上部署它？ |
| q176 | term | – | – | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 节点一致性测试是什么，它检查节点的哪些方面？ |
| q177 | identifier | 1 | 139 | 2 | 2 | 1 | 1 | 1 | 1 | 1 | kubeadm alpha 下面现在还有哪些试验性的命令？ |
| q178 | paraphrase | – | – | 3 | 1 | 2 | 3 | 1 | 1 | 1 | 新版本想先只放一小部分真实流量试试，没问题再全面切过去，在 Kubernetes 里怎么做？ |
| q179 | term | 5 | – | 1 | 2 | 3 | 11 | 2 | 3 | 3 | RuntimeClass 是什么，怎么让不同的 Pod 使用不同的容器运行时配置？ |
| q180 | troubleshoot | 127 | 50 | 1 | 1 | 2 | 3 | 1 | 1 | 1 | 想不重建 Pod 直接调大容器的 CPU，调整请求却一直显示不可行（Infeasible），这是怎么回事？ |
| q181 | howto | 2 | – | 12 | 2 | 1 | 2 | 1 | 1 | 1 | 怎么创建一个 DaemonSet，让集群里每个节点上都运行一个 Pod？ |
| q182 | identifier | – | – | 2 | 1 | 1 | 14 | 1 | 1 | 1 | 怎么用 kubectl 查看节点的 podCIDRs 和 Pod 的 status.podIPs，确认双协议栈已经生效？ |
| q183 | troubleshoot | 117 | 48 | 1 | 3 | 1 | 4 | 2 | 1 | 1 | Pod 一直处于 ImagePullBackOff 状态，这是什么意思，Kubernetes 会怎么重试拉取？ |
| q184 | term | – | – | 2 | 2 | 1 | 1 | 1 | 1 | 1 | 调度框架是什么，调度器插件可以挂在哪些扩展点上？ |
| q185 | paraphrase | – | – | 8 | 1 | 7 | 5 | 5 | 6 | 6 | 不想自己写准入 Webhook 服务，能不能用几行表达式就拦下不合规的资源，或者自动给对象加上默认标签？ |
| q186 | troubleshoot | 143 | 159 | 1 | 1 | 2 | 1 | 1 | 1 | 1 | 准备把集群升级到下一个次要版本，apt 却找不到新版本的 kubeadm 和 kubelet，这是怎么回事？ |
| q187 | paraphrase | – | 2 | 4 | 31 | 2 | 2 | 6 | 1 | 1 | 写自动化脚本调用 kubectl，怎么避免 kubectl 或集群升级以后脚本的输出变了、脚本就坏掉？ |
| q188 | howto | 4 | 186 | 6 | 5 | 1 | 1 | 7 | 1 | 1 | Pod 里的程序要调用 Kubernetes API，怎么找到 API 服务器的地址，又用什么凭据认证？ |
| q189 | term | – | 67 | 1 | 1 | 1 | 6 | 1 | 1 | 1 | Kubernetes 的网络模型要求 Pod 之间怎么通信，集群里有哪几类 IP 地址范围？ |
| q190 | identifier | – | – | 2 | 5 | 1 | 17 | 3 | 1 | 1 | 容器退出时，怎么用 terminationMessagePath 和 terminationMessagePolicy 把失败原因写出来，让 kubectl describe 看得到？ |
| q191 | term | 16 | – | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 高可用集群的堆叠 etcd 拓扑和外部 etcd 拓扑有什么区别，各有什么优缺点？ |
| q192 | troubleshoot | – | – | 1 | 2 | 2 | 1 | 1 | 1 | 1 | 把边车改成内置边车容器（放进 initContainers 并设 restartPolicy: Always）以后没有生效，可能是什么原因？ |
| q193 | identifier | – | 191 | 3 | 1 | 1 | 6 | 1 | 1 | 1 | API 服务器的 /livez 和 /readyz 端点怎么用，怎么只看其中某一项检查（比如 etcd）的结果？ |
| q194 | howto | 1 | – | 1 | 3 | 1 | 1 | 1 | 1 | 1 | 怎么用 Antrea 作为 CNI 插件，给 kubeadm 搭的集群提供 NetworkPolicy？ |
| q195 | troubleshoot | 6 | 11 | 2 | 1 | 1 | 1 | 1 | 1 | 1 | 建好了 Service，可是通过它访问后端 Pod 一直没有响应，该从哪些方面一步步排查？ |
| q196 | paraphrase | – | – | 102 | 1 | 2 | 7 | 1 | 1 | 1 | 要列出集群里成千上万个对象，一次全拿回来太大了，能不能分批一页一页地取？ |
| q197 | identifier | 141 | 152 | 29 | 123 | 5 | 45 | 15 | 2 | 7 | 怎么查看当前装的 kubeadm 是哪个版本？ |
| q198 | term | – | – | 1 | 1 | 1 | 1 | 1 | 1 | 1 | Kubernetes 推荐使用的通用标签有哪些，app.kubernetes.io/name 和 app.kubernetes.io/instance 有什么区别？ |
| q199 | paraphrase | 1 | – | 5 | 3 | 2 | 1 | 2 | 1 | 1 | Pod 里的程序要把某个域名解析到指定的 IP，又不想去改 DNS，怎么办？ |
| q200 | howto | 144 | – | 72 | 6 | 4 | 61 | 30 | 5 | 8 | 怎么查看某个节点上 kubelet 收集的节点、Pod 和容器的资源统计数据？ |
| q201 | identifier | – | – | 7 | 1 | 1 | 37 | 1 | 1 | 1 | 怎么用 kubectl 的 --as 和 --as-group 伪装成另一个用户，检查他能不能执行某个操作？ |
| q202 | term | – | – | 1 | 1 | 1 | 2 | 1 | 1 | 1 | Kubernetes 的 IPv4/IPv6 双协议栈能提供哪些功能，启用它需要满足什么条件？ |
| q203 | howto | 111 | – | 1 | 4 | 1 | 3 | 1 | 1 | 1 | 怎么用 openssl 之类的工具，手动给集群生成 CA 和 API 服务器证书？ |
| q204 | troubleshoot | 49 | 141 | 1 | 1 | 2 | 1 | 1 | 2 | 1 | kubeadm init 一直卡在拉取控制面组件的镜像，能不能先查出需要哪些镜像，提前拉好？ |
| q205 | paraphrase | 1 | – | 1 | 3 | 3 | 1 | 1 | 3 | 1 | 在 Windows 上用 PowerShell 敲 kubectl 命令，能不能按 Tab 键自动带出后面的子命令和参数？ |
| q206 | paraphrase | – | – | 14 | 7 | 2 | 1 | 1 | 2 | 1 | 我是写应用的开发者，不管集群，部署之前自己这边在安全上该检查哪些设置？ |
| q207 | howto | – | – | 1 | 1 | 13 | 1 | 1 | 7 | 1 | 怎么创建和删除名字空间，用它把一个集群分成开发和生产两套环境？ |
| q208 | troubleshoot | – | 3 | 1 | 11 | 1 | 1 | 1 | 1 | 1 | 想删掉一个 PodGroup，它却一直删不掉，停在删除中，这是为什么？ |
| q209 | paraphrase | – | – | 1 | 3 | 29 | 1 | 2 | 11 | 2 | 想练手部署一个有网页前端、后面接主从数据库的多层网站，文档里有没有一步步带着做的例子？ |
| q210 | term | – | – | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 卷快照类（VolumeSnapshotClass）是什么，它的删除策略 deletionPolicy 起什么作用？ |
| q211 | identifier | 1 | – | 1 | 1 | 1 | 1 | 1 | 1 | 1 | Kubernetes 官方公布的 CVE 列表能不能用 RSS 或 JSON Feed 订阅？ |
| q212 | howto | 55 | – | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 怎么不用 root 权限运行 kubelet、容器运行时这些节点组件（也就是 Rootless 模式）？ |
| q213 | identifier | 75 | – | 1 | 1 | 2 | 4 | 1 | 1 | 1 | 怎么用 kompose convert 把 docker-compose.yaml 转成 Kubernetes 的 Deployment 和 Service 清单？ |
| q214 | troubleshoot | – | – | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 给 CRD 写了结构化模式以后，创建定制对象时在 spec 里多写的字段保存后就不见了，为什么？ |
| q215 | troubleshoot | – | – | 1 | 1 | 1 | 12 | 1 | 1 | 1 | API 服务器忙的时候，有些请求一直排队或被拒绝，怎么查它们被分到了哪个 FlowSchema 和优先级？ |
| q216 | term | – | – | 1 | 1 | 2 | 10 | 1 | 1 | 1 | 存储容量跟踪是什么，调度器怎么借助 CSIStorageCapacity 避免把 Pod 放到存储不够的节点上？ |
| q217 | howto | 111 | – | 1 | 1 | 1 | 3 | 1 | 1 | 1 | 集群的 CA 证书要换新的，怎么手动轮换 CA 证书而不让集群中断？ |
| q218 | paraphrase | – | – | 167 | 2 | 10 | 35 | 7 | 7 | 5 | kubelet 进程卡死不响应了，能不能让操作系统自己发现并把它重启？ |
| q219 | identifier | 28 | – | 1 | 1 | 1 | 10 | 1 | 1 | 1 | 怎么用 kubectl create deployment 部署第一个应用，再用 kubectl get deployments 查看它？ |
| q220 | term | 2 | 52 | 1 | 1 | 1 | 2 | 1 | 1 | 1 | seccomp 是什么，Kubernetes 里有哪几种方式给 Pod 或容器指定 seccomp 配置文件？ |
| q221 | howto | – | 35 | 1 | 1 | 1 | 4 | 1 | 1 | 1 | 怎么让 Pod 用 PersistentVolume 做存储，从创建 PV、PVC 到挂进 Pod 要做哪几步？ |
| q222 | paraphrase | 3 | 8 | 4 | 39 | 70 | 2 | 5 | 47 | 12 | 容器里的程序想知道自己所在 Pod 的名字、标签和资源限制，又不想去调 API，有什么办法？ |
| q223 | troubleshoot | 6 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 节点从 Docker Engine 换成别的容器运行时以后，有的监控或安全代理拿不到容器的数据了，怎么查哪些代理还依赖 Docker？ |
| q224 | identifier | 4 | 58 | 1 | 2 | 1 | 1 | 1 | 1 | 1 | 用 --authorization-webhook-config-file 开启 Webhook 鉴权模式时，配置文件怎么写，API 服务器发给外部服务的 SubjectAccessReview 长什么样？ |
| q225 | troubleshoot | – | – | 2 | 1 | 1 | 12 | 1 | 1 | 1 | 在一个命名空间里创建 Pod 被拒绝，提示容器的内存请求低于允许的最小值，这是怎么回事？ |
| q226 | identifier | 1 | – | 5 | 1 | 1 | 1 | 1 | 1 | 1 | 怎么用 kube-apiserver 的 --runtime-config 参数开启或关闭某个 API 版本？ |
| q227 | howto | – | – | 1 | 5 | 1 | 4 | 1 | 1 | 1 | 下载的 Kubernetes 二进制文件和容器镜像，怎么验证它们确实带着官方的签名？ |
| q228 | paraphrase | 2 | 7 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 有一批差不多的活，每个只差一个参数，想从一份模板批量生成很多个 Job 一起跑，怎么弄？ |
| q229 | howto | – | – | 2 | 17 | 1 | 5 | 4 | 1 | 1 | 升级 Kubernetes 集群大致要按什么顺序做，升级完以后还有哪些收尾工作？ |
| q230 | identifier | 30 | 151 | 2 | 3 | 8 | 2 | 1 | 6 | 1 | kubeadm upgrade plan、apply、node 这几个子命令分别在什么时候用？ |
| q231 | term | – | – | 1 | 2 | 2 | 3 | 1 | 2 | 1 | Kubernetes 里的控制器是什么，控制回路是怎么让集群的当前状态向期望状态靠拢的？ |
| q232 | paraphrase | 148 | – | 2 | 13 | 6 | 7 | 5 | 6 | 6 | 集群的 API 服务器没有暴露到公网，我只能 SSH 登录一台跳板机，怎么在自己电脑上用 kubectl 访问它？ |
| q233 | identifier | 43 | – | 1 | 1 | 1 | 1 | 1 | 1 | 1 | kubelet 在节点的 /var/lib/kubelet 下面都放了什么，它的证书和设备插件的检查点文件分别在哪？ |
| q234 | howto | 138 | 149 | 1 | 6 | 2 | 15 | 2 | 1 | 1 | 怎么查看 kubeadm 集群里现有的引导令牌，并删掉不再需要的？ |
| q235 | term | 1 | – | 3 | 1 | 1 | 2 | 1 | 1 | 1 | Pod 开销（Pod Overhead）是什么，它对调度和资源配额有什么影响？ |
| q236 | term | 1 | – | 1 | 3 | 2 | 1 | 1 | 2 | 1 | CGroup v2 是什么，和 v1 相比有哪些改进，Kubernetes 节点要用它需要满足什么条件？ |
| q237 | paraphrase | – | 27 | 7 | 1 | 39 | 2 | 3 | 28 | 8 | Pod 通过动态资源分配拿到了一块设备，容器里的程序怎么知道分到的是哪块设备、它有什么属性？ |
| q238 | term | – | – | 1 | 1 | 1 | 9 | 1 | 1 | 1 | 准入控制器是什么，它在 API 服务器处理请求的哪个阶段起作用？ |
| q239 | howto | 10 | 146 | 1 | 4 | 3 | 1 | 1 | 3 | 1 | kubeadm 搭的集群里，怎么给另一个用户生成一个能访问集群的 kubeconfig 文件？ |
| q240 | paraphrase | – | – | 2 | 2 | 1 | 1 | 2 | 1 | 1 | 好几个团队要共用一个集群，怎么让他们彼此隔开，谁也看不到、抢不走别人的资源？ |
| q241 | term | 2 | – | 1 | 1 | 1 | 1 | 1 | 1 | 1 | ReplicationController 是什么，为什么现在推荐用 Deployment 加 ReplicaSet 来代替它？ |
| q242 | troubleshoot | – | – | 1 | 16 | 3 | 6 | 1 | 2 | 1 | 创建对象时报错说名称不合法、不是有效的 DNS 子域名，对象的名称到底要满足哪些规则？ |
| q243 | term | 14 | 23 | 2 | 1 | 3 | 3 | 1 | 1 | 1 | Pod 级资源管理器是什么，它和按容器分别分配 CPU、内存的做法有什么不同？ |
| q244 | identifier | – | – | 1 | 1 | 1 | 5 | 1 | 1 | 1 | 怎么让 kube-apiserver 和 kubelet 用 OpenTelemetry 导出追踪数据，配置里要写什么？ |
| q245 | identifier | 1 | – | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 怎么用 --authorization-mode=ABAC 和 --authorization-policy-file 开启 ABAC 鉴权，策略文件里每一行怎么写？ |
| q246 | howto | 129 | 140 | 1 | 3 | 2 | 4 | 1 | 1 | 1 | 怎么查看 kubeadm 集群里各个证书还剩多久过期？ |
| q247 | paraphrase | – | 1 | 12 | 13 | 1 | 2 | 9 | 1 | 2 | 刚开始用 kubectl，命令那么多，大致能分成哪几类，各自是用来干什么的？ |
| q248 | howto | – | – | 1 | 1 | 1 | 7 | 1 | 1 | 1 | 之前给 Secret 开了静态加密，现在想关掉，怎么把已经加密存储的数据解密回去？ |
| q249 | troubleshoot | 2 | – | 1 | 1 | 3 | 1 | 1 | 2 | 1 | 用 kubectl patch 给 Deployment 的 Pod 加一个容器，换成 --type merge 以后原来的容器被整个替换掉了，为什么？ |
| q250 | identifier | 30 | – | 1 | 1 | 1 | 4 | 1 | 1 | 1 | DRA 的标准设备属性 resource.kubernetes.io/numaNode、pciBusID 表示什么，matchAttribute 约束怎么用它们？ |
| q251 | term | – | – | 1 | 10 | 1 | 16 | 3 | 1 | 1 | 服务账号（ServiceAccount）是什么，和给人用的普通用户账号有什么区别？ |
| q252 | troubleshoot | – | – | 112 | 2 | 12 | 13 | 2 | 8 | 2 | 给一个对象的 ownerReferences 指向了另一个名字空间里的对象，集群里出现了 OwnerRefInvalidNamespace 警告事件，这是为什么？ |
| q253 | troubleshoot | – | – | – | 43 | – | 301 | 103 | 133 | 141 | 节点上明明装了 4 块 GPU，kubectl describe node 里可分配的却只剩 3 块，这是怎么回事？ |
| q254 | term | 1 | – | 1 | 5 | 2 | 1 | 1 | 1 | 1 | 启动引导令牌（Bootstrap Token）是什么，令牌是什么格式，在集群里以什么形式存放？ |
| q255 | paraphrase | 76 | 121 | 144 | 56 | 1 | 59 | 12 | 1 | 2 | 常用的一串 kubectl 操作，能不能包装成一个自己的新子命令，像内置命令那样用 kubectl 来调？ |
| q256 | troubleshoot | 3 | – | 17 | 27 | 4 | 7 | 5 | 4 | 2 | 集群建好以后才发现默认的 Service IP 网段和公司内网冲突，能不能把它换成别的网段？ |
| q257 | howto | – | – | 11 | 3 | 3 | 9 | 5 | 3 | 4 | 怎么给容器设置启动之后马上要做的操作，以及被停止之前要先做的操作？ |
| q258 | paraphrase | 1 | – | 3 | 2 | 10 | 1 | 2 | 5 | 2 | 想限制容器里的进程能用哪些系统调用、能访问哪些文件，Linux 本身提供了哪些手段，Kubernetes 里怎么用？ |
| q259 | troubleshoot | 2 | – | 3 | 2 | 2 | 1 | 1 | 2 | 1 | 新节点的 kubelet 启动引导时提交的证书签名请求一直没人批复，节点拿不到客户端证书，要怎么配置自动批复？ |
| q260 | identifier | 1 | – | 3 | 1 | 1 | 1 | 1 | 1 | 1 | KYAML 格式里对象用 {}、数组用 []、字符串必须加双引号，这和普通的 YAML 写法有什么不同？ |
