# Evaluation: tuning half

- date: 2026-12-09
- labels: `eval/k8s-zh/questions.md`, digest `32160490d331d99a`; 50 questions in this half
- split: `eval/k8s-zh/split-2.json`, seed 20261207; extends `split.json` (digest `b4cad2cf01d023e5`)
- index: `data/k8s-zh.db`, 1697 files
- weights: `config/strategy_weights.json`, digest `68304e49e44b5c6d`; configured unit_share 0.5, segmenter jieba
- graph: 162 linked entities, 1387 links, glossary `reference/glossary`, digest `2bbe8956d5fe0bc4`

NDCG@10 is the objective; MRR, Hit@1, Hit@10 and P@10 are tripwires. ties@1 counts questions whose first place was shared and then broken by path. W/T/L compares each system's NDCG@10 question by question with the configured weights at unit_share 0.5: on a few dozen questions, a gap in the means that rests on two or three questions is not a finding. p is a two-sided sign test on the wins and losses, ties left out; with many rows, some small p values are expected by chance.

| system | unit_share | NDCG@10 | MRR | Hit@1 | Hit@10 | P@10 | ties@1 | W/T/L | p |
|---|---|---|---|---|---|---|---|---|---|
| file_name | – | 0.202 | 0.321 | 0.280 | 0.400 | 0.060 | 29/50 | 2/7/41 | < 0.001 |
| file_path | – | 0.072 | 0.126 | 0.080 | 0.180 | 0.026 | 26/50 | 1/4/45 | < 0.001 |
| section | 0.5 | 0.528 | 0.640 | 0.520 | 0.860 | 0.164 | 9/50 | 12/12/26 | 0.03 |
| section | 1 | 0.514 | 0.628 | 0.500 | 0.880 | 0.162 | 20/50 | 11/9/30 | 0.004 |
| fts | 0.5 | 0.422 | 0.504 | 0.340 | 0.760 | 0.150 | 7/50 | 5/9/36 | < 0.001 |
| fts | 1 | 0.435 | 0.517 | 0.360 | 0.800 | 0.156 | 14/50 | 9/9/32 | < 0.001 |
| graph | – | 0.224 | 0.358 | 0.320 | 0.400 | 0.064 | 6/50 | 6/6/38 | < 0.001 |
| rrf | 0.5 | 0.483 | 0.598 | 0.460 | 0.820 | 0.162 | 0/50 | 10/11/29 | 0.003 |
| rrf | 1 | 0.510 | 0.632 | 0.520 | 0.860 | 0.174 | 0/50 | 13/10/27 | 0.04 |
| weights | 0.5 | 0.622 | 0.694 | 0.600 | 0.900 | 0.218 | 1/50 | – | – |
| weights | 1 | 0.636 | 0.709 | 0.600 | 0.920 | 0.228 | 2/50 | 14/20/16 | 0.86 |
| weights+graph | 0.5 | 0.613 | 0.705 | 0.600 | 0.920 | 0.208 | 0/50 | 15/17/18 | 0.73 |
| weights+graph | 1 | 0.606 | 0.697 | 0.580 | 0.940 | 0.206 | 0/50 | 17/13/20 | 0.74 |

## Rank fusion over chosen paths

Each row fuses only the paths it names (segmenter jieba); W/T/L and p compare it with the configured weights, as above.

| paths | unit_share | NDCG@10 | MRR | Hit@1 | Hit@10 | P@10 | W/T/L | p |
|---|---|---|---|---|---|---|---|---|
| section+fts | 0.5 | 0.532 | 0.653 | 0.500 | 0.820 | 0.180 | 14/10/26 | 0.08 |
| section+fts | 1 | 0.588 | 0.705 | 0.560 | 0.920 | 0.200 | 18/10/22 | 0.64 |
| section+fts+graph | 0.5 | 0.481 | 0.592 | 0.420 | 0.920 | 0.180 | 11/7/32 | 0.002 |
| section+fts+graph | 1 | 0.486 | 0.594 | 0.420 | 0.920 | 0.180 | 14/7/29 | 0.03 |

Best on this half: section+fts at unit_share 1 (highest mean NDCG@10; a tie goes to fewer paths, then the lower unit_share).
Best that includes the graph path: section+fts+graph at unit_share 1.

## Pairs compared

Each row compares two systems named before the run (segmenter jieba): W/T/L counts the questions on which the first scored a higher, equal or lower NDCG@10 than the second.

| first | second | NDCG@10 first | NDCG@10 second | W/T/L | p |
|---|---|---|---|---|---|
| weights+graph u=0.5 | weights u=0.5 | 0.613 | 0.622 | 15/17/18 | 0.73 |
| rrf:section+fts+graph u=1 | rrf:section+fts u=1 | 0.486 | 0.588 | 12/9/29 | 0.01 |

## Ablation (unit_share 0.5)

Each row switches one component off and keeps everything else. A path is switched off by taking out its rates, so a file that only it found leaves the candidates; the other weights are not rescaled. A profile is dropped from the max-merge. W/T/L counts the questions on which the system without the component scored a higher, equal or lower NDCG@10 than the system it was taken from: its losses are the questions the component helped, listed under "worse without".

| system | switched off | kind | NDCG@10 with | NDCG@10 without | change | W/T/L | p | worse without | better without |
|---|---|---|---|---|---|---|---|---|---|
| weights | file_name | path | 0.622 | 0.583 | -0.038 | 10/25/15 | 0.42 | q10, q15, q16, q20, q23, q40, q41, q49, q57, q70, q82, q84, q86, q92, q99 | q27, q30, q33, q44, q58, q65, q74, q83, q96, q100 |
| weights | file_path | path | 0.622 | 0.621 | -0.001 | 4/41/5 | 1.00 | q16, q39, q41, q57, q74 | q15, q44, q67, q75 |
| weights | section | path | 0.622 | 0.500 | -0.121 | 6/11/33 | < 0.001 | q01, q03, q10, q11, q16, q20, q22, q23, q27, q29, q30, q33, q39, q40, q41, q49, q50, q55, q57, q67, q69, q70, q73, q74, q75, q82, q83, q84, q86, q92, q94, q95, q99 | q04, q08, q15, q47, q96, q100 |
| weights | fts | path | 0.622 | 0.563 | -0.059 | 11/12/27 | 0.01 | q03, q04, q08, q15, q20, q22, q23, q27, q30, q33, q39, q41, q44, q47, q49, q50, q55, q65, q69, q70, q74, q75, q83, q84, q92, q95, q100 | q10, q11, q16, q57, q67, q73, q80, q82, q86, q96, q99 |
| weights | balanced | profile | 0.622 | 0.622 | +0.000 | 0/50/0 | 1.00 | – | – |
| weights | multi | profile | 0.622 | 0.622 | +0.000 | 0/50/0 | 1.00 | – | – |
| weights | precise | profile | 0.622 | 0.612 | -0.010 | 4/39/7 | 0.55 | q15, q16, q20, q33, q41, q49, q99 | q27, q40, q58, q74 |
| weights | semantic | profile | 0.622 | 0.622 | +0.000 | 0/50/0 | 1.00 | – | – |
| weights+graph | file_name | path | 0.613 | 0.596 | -0.017 | 11/25/14 | 0.69 | q10, q15, q20, q23, q29, q33, q40, q65, q67, q82, q83, q84, q86, q92 | q16, q22, q27, q30, q41, q44, q70, q74, q96, q99, q100 |
| weights+graph | file_path | path | 0.613 | 0.611 | -0.002 | 6/41/3 | 0.51 | q10, q39, q92 | q15, q41, q44, q75, q83, q99 |
| weights+graph | section | path | 0.613 | 0.495 | -0.117 | 7/13/30 | < 0.001 | q03, q08, q10, q11, q16, q22, q23, q24, q27, q29, q33, q39, q40, q44, q50, q65, q67, q69, q70, q73, q74, q75, q80, q82, q83, q84, q86, q94, q95, q99 | q01, q04, q20, q30, q47, q96, q100 |
| weights+graph | fts | path | 0.613 | 0.514 | -0.099 | 10/13/27 | 0.008 | q01, q03, q04, q08, q15, q22, q23, q24, q29, q30, q33, q39, q44, q47, q50, q65, q67, q69, q70, q73, q74, q75, q83, q84, q94, q95, q100 | q10, q11, q20, q49, q55, q80, q86, q92, q96, q99 |
| weights+graph | graph | path | 0.613 | 0.622 | +0.009 | 18/17/15 | 0.73 | q01, q15, q16, q24, q27, q30, q39, q40, q44, q55, q67, q80, q82, q96, q99 | q03, q08, q20, q22, q29, q33, q41, q49, q57, q65, q70, q74, q83, q84, q86, q92, q94, q95 |
| weights+graph | balanced | profile | 0.613 | 0.613 | +0.000 | 0/50/0 | 1.00 | – | – |
| weights+graph | multi | profile | 0.613 | 0.619 | +0.006 | 8/39/3 | 0.23 | q24, q80, q99 | q03, q20, q29, q49, q57, q65, q67, q84 |
| weights+graph | precise | profile | 0.613 | 0.584 | -0.029 | 10/23/17 | 0.25 | q03, q08, q22, q33, q39, q44, q65, q67, q69, q70, q73, q83, q84, q86, q94, q95, q96 | q15, q23, q24, q27, q29, q30, q40, q55, q80, q99 |
| weights+graph | semantic | profile | 0.613 | 0.613 | +0.000 | 0/50/0 | 1.00 | – | – |

## NDCG@10 by question type (unit_share 0.5)

| system | howto (10) | identifier (10) | paraphrase (10) | term (10) | troubleshoot (10) |
|---|---|---|---|---|---|
| file_name | 0.152 | 0.361 | 0.030 | 0.285 | 0.180 |
| file_path | 0.000 | 0.179 | 0.048 | 0.028 | 0.106 |
| section | 0.600 | 0.631 | 0.266 | 0.663 | 0.480 |
| fts | 0.546 | 0.622 | 0.219 | 0.469 | 0.251 |
| graph | 0.232 | 0.138 | 0.107 | 0.461 | 0.184 |
| rrf | 0.512 | 0.562 | 0.256 | 0.713 | 0.372 |
| weights | 0.729 | 0.777 | 0.275 | 0.771 | 0.556 |
| weights+graph | 0.743 | 0.753 | 0.276 | 0.800 | 0.493 |
| weights-file_name | 0.717 | 0.736 | 0.286 | 0.713 | 0.464 |
| weights-file_path | 0.727 | 0.753 | 0.275 | 0.789 | 0.560 |
| weights-section | 0.578 | 0.706 | 0.229 | 0.590 | 0.400 |
| weights-fts | 0.620 | 0.668 | 0.239 | 0.700 | 0.587 |
| weights-balanced | 0.729 | 0.777 | 0.275 | 0.771 | 0.556 |
| weights-multi | 0.729 | 0.777 | 0.275 | 0.771 | 0.556 |
| weights-precise | 0.726 | 0.769 | 0.287 | 0.756 | 0.522 |
| weights-semantic | 0.729 | 0.777 | 0.275 | 0.771 | 0.556 |
| weights+graph-file_name | 0.758 | 0.742 | 0.268 | 0.749 | 0.462 |
| weights+graph-file_path | 0.743 | 0.738 | 0.276 | 0.804 | 0.493 |
| weights+graph-section | 0.618 | 0.650 | 0.164 | 0.708 | 0.337 |
| weights+graph-fts | 0.636 | 0.644 | 0.124 | 0.705 | 0.459 |
| weights+graph-graph | 0.729 | 0.777 | 0.275 | 0.771 | 0.556 |
| weights+graph-balanced | 0.743 | 0.753 | 0.276 | 0.800 | 0.493 |
| weights+graph-multi | 0.743 | 0.753 | 0.259 | 0.804 | 0.534 |
| weights+graph-precise | 0.727 | 0.713 | 0.229 | 0.746 | 0.505 |
| weights+graph-semantic | 0.743 | 0.753 | 0.276 | 0.800 | 0.493 |

## Best unit_share on this half

Highest mean NDCG@10; a tie goes to the configured value.

- section: 0.5
- fts: 1
- rrf: 1
- weights: 1
- weights+graph: 0.5

## Per question (unit_share 0.5)

Rank of the first relevant page; – means no relevant page was retrieved at all.

| id | type | file_name | file_path | section | fts | graph | rrf | weights | weights+graph | question |
|---|---|---|---|---|---|---|---|---|---|---|
| q01 | term | – | – | 1 | 3 | 1 | 1 | 1 | 1 | 污点和容忍度是什么？ |
| q03 | paraphrase | – | – | 4 | 2 | 3 | 2 | 3 | 3 | 容器老是因为内存不够被系统杀掉，该怎么处理？ |
| q04 | howto | 12 | – | 1 | 1 | – | 1 | 1 | 1 | 如何给命名空间设置 CPU 和内存的总配额？ |
| q08 | troubleshoot | – | – | 3 | 1 | – | 3 | 1 | 2 | 容器反复重启，状态显示 CrashLoopBackOff，怎么查原因？ |
| q10 | identifier | 1 | 1 | 2 | 2 | – | 3 | 1 | 1 | 用 kubectl port-forward 访问集群里的应用 |
| q11 | paraphrase | – | – | 4 | 53 | – | 14 | 5 | 5 | 怎么让集群外面的用户访问到我部署的应用？ |
| q15 | term | 1 | – | 9 | 2 | 1 | 2 | 2 | 1 | ConfigMap 和 Secret 有什么区别？ |
| q16 | howto | 111 | 36 | 12 | 15 | 91 | 4 | 7 | 3 | 怎么把配置文件以文件的形式挂载进 Pod？ |
| q20 | term | 1 | – | 8 | 5 | 1 | 1 | 1 | 1 | 什么时候该用 StatefulSet 而不是 Deployment？ |
| q22 | howto | 2 | – | 1 | 2 | 1 | 2 | 1 | 1 | Job 执行完之后，怎么让它自动被清理掉？ |
| q23 | howto | 24 | – | 4 | 1 | 5 | 2 | 1 | 1 | 如何根据 CPU 使用率自动扩缩 Pod 的副本数？ |
| q24 | paraphrase | – | – | 88 | 136 | 30 | 90 | 101 | 10 | 访问量突然变大的时候，能不能让服务的实例数自己涨上去？ |
| q27 | howto | – | – | 2 | 3 | 1 | 15 | 3 | 1 | 怎么用网络策略限制 Pod 之间的访问？ |
| q28 | paraphrase | – | – | 5 | 183 | 21 | 64 | 96 | 24 | 只允许前端连后端数据库，别的 Pod 一律不让连，怎么做？ |
| q29 | troubleshoot | 1 | 3 | 1 | 6 | 38 | 1 | 1 | 2 | 集群里的 DNS 解析不了 Service 的名字，怎么排查？ |
| q30 | term | 12 | – | 1 | 6 | 1 | 2 | 2 | 1 | RBAC 里 Role 和 ClusterRole 有什么区别？ |
| q33 | howto | 142 | 155 | 2 | 10 | – | 7 | 3 | 4 | 用 kubeadm 搭建高可用的控制平面，要怎么做？ |
| q35 | howto | 17 | – | 1 | 1 | 1 | 1 | 1 | 1 | 怎么备份和恢复 etcd 的数据？ |
| q39 | identifier | – | 1 | 3 | 2 | 1 | 3 | 1 | 1 | 用 kubectl logs 查看上一次崩溃的容器的日志 |
| q40 | term | 1 | 14 | 1 | 1 | 1 | 1 | 1 | 1 | Pod 的 QoS 类有哪几种，是怎么划分的？ |
| q41 | identifier | 15 | 13 | 51 | 16 | 30 | 1 | 6 | 11 | Pod 的 restartPolicy 可以设成哪几种值，各有什么区别？ |
| q44 | identifier | – | 1 | 2 | 1 | 26 | 13 | 1 | 1 | kubectl create、kubectl expose 这类指令式命令，怎么用来创建、更新和删除对象？ |
| q47 | identifier | – | – | 3 | 1 | – | 1 | 1 | 1 | 控制平面组件的 --emulated-version 参数是做什么用的？ |
| q49 | troubleshoot | 1 | – | 12 | 1 | 2 | 1 | 1 | 1 | StatefulSet 里有个 Pod 一直起不来，后面的 Pod 也都没有创建，怎么排查？ |
| q50 | paraphrase | – | – | 2 | 1 | – | 1 | 1 | 1 | 想让同一个应用的几个副本分散到不同的可用区，别全挤在一处，怎么配置？ |
| q53 | paraphrase | – | – | 13 | 49 | – | 16 | 24 | 58 | 想监控每个控制平面组件自己是否健康，有没有现成的指标可以直接用？ |
| q55 | howto | 1 | – | 1 | 2 | 1 | 1 | 1 | 1 | 怎么用 Cilium 给集群提供网络策略支持？ |
| q56 | identifier | 1 | – | 1 | 2 | – | 1 | 1 | 1 | ip-masq-agent 是做什么的，怎么配置它？ |
| q57 | troubleshoot | 1 | 2 | 1 | 4 | 1 | 1 | 1 | 1 | 用 YAML 文件创建 Secret 时报 base64 解码错误，是哪里写错了？ |
| q58 | paraphrase | 3 | 2 | 16 | 14 | – | 1 | 12 | 19 | 想给集群加一套自己的 API，又不想用 CRD，还有别的办法吗？ |
| q65 | term | 16 | – | 1 | 1 | – | 1 | 1 | 1 | kubelet 的 CPU 管理策略 none 和 static 有什么区别？ |
| q67 | troubleshoot | 8 | 2 | 1 | 2 | 1 | 1 | 1 | 1 | 给 Service 手动指定 ClusterIP 时提示这个 IP 已经被占用，怎么避免这种冲突？ |
| q69 | identifier | 18 | – | 1 | 1 | 1 | 2 | 1 | 1 | 怎么手动给一个 ServiceAccount 创建长期有效的 API 令牌 Secret？ |
| q70 | troubleshoot | 203 | – | 1 | 2 | 132 | 8 | 1 | 1 | 应用部署好了但运行不正常，先用哪些 kubectl 命令查看 Pod 和节点的情况？ |
| q73 | paraphrase | – | – | 1 | 3 | – | 4 | 8 | 8 | 前端程序要调用后端的接口，在集群里该怎么让它找到并连上后端？ |
| q74 | identifier | 1 | 1 | 1 | 1 | 14 | 1 | 1 | 1 | kubectl debug node 怎么用来进入节点排查问题？ |
| q75 | troubleshoot | – | 190 | 5 | 4 | – | 11 | 6 | 6 | 升级 Kubernetes 之后，原来的 YAML 报错说找不到对应的 API 版本，怎么办？ |
| q76 | howto | 1 | – | 1 | 1 | – | 1 | 1 | 1 | 怎么在 Kubernetes 上部署一个 ZooKeeper 集群？ |
| q77 | term | – | – | 1 | 1 | 1 | 1 | 1 | 1 | 混合版本代理是什么，解决什么问题？ |
| q80 | paraphrase | – | – | 5 | 71 | 1 | 28 | 25 | 2 | 集群里的服务之间想用 HTTPS 通信，证书能让 Kubernetes 帮忙签发吗？ |
| q82 | troubleshoot | 75 | – | 1 | 163 | 22 | 56 | 2 | 1 | kubectl 连不上集群，一直报连接被拒绝或者超时，怎么排查？ |
| q83 | identifier | 1 | – | 1 | 1 | 24 | 2 | 1 | 1 | Pod 里的 ephemeral 卷（通用临时卷）怎么用，它和 emptyDir 有什么不同？ |
| q84 | paraphrase | 9 | – | 2 | 1 | – | 1 | 1 | 7 | 跑低延迟的计算任务时，想让分到的 CPU 和加速卡都在同一个 NUMA 节点上，kubelet 能做到吗？ |
| q86 | term | 47 | 142 | 1 | 6 | – | 3 | 3 | 3 | kubeadm init 的各个阶段（phase）是什么，能不能只执行其中一部分？ |
| q92 | troubleshoot | 5 | 118 | 13 | 23 | 33 | 3 | 8 | 4 | Pod 状态一直显示 Init:0/2，卡在初始化阶段，怎么排查？ |
| q94 | term | – | – | 1 | 11 | – | 3 | 1 | 2 | Kubernetes 的控制面和工作节点各自要用到哪些端口和协议？ |
| q95 | howto | – | – | 1 | 2 | – | 1 | 1 | 1 | 怎么限制容器里的程序只能使用必要的系统调用？ |
| q96 | identifier | 1 | – | 1 | 2 | 2 | 1 | 2 | 2 | LimitRange 的 default 和 defaultRequest 怎么写，才能给没声明资源的容器设上默认的 CPU 请求和限制？ |
| q99 | troubleshoot | 4 | – | 1 | 82 | 1 | 6 | 4 | 3 | Pod 被别的 Pod 抢占后赶走了，这是什么机制，怎么避免？ |
| q100 | term | 1 | 4 | 1 | 1 | – | 1 | 1 | 1 | 编组调度（Gang Scheduling）是什么？ |
