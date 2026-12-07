# Evaluation: tuning half

- date: 2026-12-07
- labels: `eval/k8s-zh/questions.md`, digest `32160490d331d99a`; 50 questions in this half
- split: `eval/k8s-zh/split-2.json`, seed 20261207; extends `split.json` (digest `b4cad2cf01d023e5`)
- index: `data/k8s-zh.db`, 1697 files
- weights: `config/strategy_weights.json`, digest `68304e49e44b5c6d`; configured unit_share 0.5, segmenter jieba; compared: jieba, bigram

NDCG@10 is the objective; MRR, Hit@1, Hit@10 and P@10 are tripwires. ties@1 counts questions whose first place was shared and then broken by path. W/T/L compares each system's NDCG@10 question by question with the configured weights at unit_share 0.5 and segmenter jieba: on a few dozen questions, a gap in the means that rests on two or three questions is not a finding. p is a two-sided sign test on the wins and losses, ties left out; with many rows, some small p values are expected by chance.

| system | unit_share | segmenter | NDCG@10 | MRR | Hit@1 | Hit@10 | P@10 | ties@1 | W/T/L | p |
|---|---|---|---|---|---|---|---|---|---|---|
| file_name | – | jieba | 0.202 | 0.321 | 0.280 | 0.400 | 0.060 | 29/50 | 2/7/41 | < 0.001 |
| file_name | – | bigram | 0.202 | 0.321 | 0.280 | 0.400 | 0.060 | 29/50 | 2/7/41 | < 0.001 |
| file_path | – | jieba | 0.072 | 0.126 | 0.080 | 0.180 | 0.026 | 26/50 | 1/4/45 | < 0.001 |
| file_path | – | bigram | 0.072 | 0.126 | 0.080 | 0.180 | 0.026 | 26/50 | 1/4/45 | < 0.001 |
| section | 0 | jieba | 0.501 | 0.618 | 0.460 | 0.880 | 0.154 | 8/50 | 13/12/25 | 0.07 |
| section | 0 | bigram | 0.471 | 0.551 | 0.420 | 0.860 | 0.156 | 14/50 | 11/9/30 | 0.004 |
| section | 0.25 | jieba | 0.539 | 0.655 | 0.540 | 0.900 | 0.168 | 8/50 | 15/11/24 | 0.20 |
| section | 0.25 | bigram | 0.492 | 0.578 | 0.460 | 0.860 | 0.160 | 11/50 | 14/10/26 | 0.08 |
| section | 0.5 | jieba | 0.528 | 0.640 | 0.520 | 0.860 | 0.164 | 9/50 | 12/12/26 | 0.03 |
| section | 0.5 | bigram | 0.503 | 0.592 | 0.480 | 0.860 | 0.164 | 12/50 | 15/9/26 | 0.12 |
| section | 0.75 | jieba | 0.523 | 0.636 | 0.520 | 0.900 | 0.164 | 9/50 | 12/10/28 | 0.02 |
| section | 0.75 | bigram | 0.499 | 0.584 | 0.460 | 0.840 | 0.164 | 12/50 | 14/9/27 | 0.06 |
| section | 1 | jieba | 0.514 | 0.628 | 0.500 | 0.880 | 0.162 | 20/50 | 11/9/30 | 0.004 |
| section | 1 | bigram | 0.465 | 0.562 | 0.440 | 0.760 | 0.152 | 24/50 | 11/11/28 | 0.009 |
| fts | 0 | jieba | 0.327 | 0.386 | 0.240 | 0.720 | 0.132 | 29/50 | 3/7/40 | < 0.001 |
| fts | 0 | bigram | 0.331 | 0.423 | 0.260 | 0.760 | 0.134 | 18/50 | 5/7/38 | < 0.001 |
| fts | 0.25 | jieba | 0.397 | 0.470 | 0.340 | 0.760 | 0.150 | 7/50 | 5/9/36 | < 0.001 |
| fts | 0.25 | bigram | 0.382 | 0.457 | 0.280 | 0.800 | 0.150 | 4/50 | 6/8/36 | < 0.001 |
| fts | 0.5 | jieba | 0.422 | 0.504 | 0.340 | 0.760 | 0.150 | 7/50 | 5/9/36 | < 0.001 |
| fts | 0.5 | bigram | 0.410 | 0.494 | 0.320 | 0.820 | 0.154 | 6/50 | 6/8/36 | < 0.001 |
| fts | 0.75 | jieba | 0.438 | 0.518 | 0.360 | 0.800 | 0.160 | 8/50 | 7/9/34 | < 0.001 |
| fts | 0.75 | bigram | 0.413 | 0.507 | 0.340 | 0.800 | 0.154 | 9/50 | 7/8/35 | < 0.001 |
| fts | 1 | jieba | 0.435 | 0.517 | 0.360 | 0.800 | 0.156 | 14/50 | 9/9/32 | < 0.001 |
| fts | 1 | bigram | 0.397 | 0.470 | 0.300 | 0.800 | 0.148 | 16/50 | 7/7/36 | < 0.001 |
| rrf | 0 | jieba | 0.479 | 0.600 | 0.480 | 0.820 | 0.162 | 0/50 | 11/9/30 | 0.004 |
| rrf | 0 | bigram | 0.493 | 0.626 | 0.520 | 0.820 | 0.170 | 0/50 | 13/10/27 | 0.04 |
| rrf | 0.25 | jieba | 0.484 | 0.594 | 0.460 | 0.820 | 0.166 | 0/50 | 11/10/29 | 0.006 |
| rrf | 0.25 | bigram | 0.489 | 0.609 | 0.480 | 0.820 | 0.168 | 0/50 | 11/10/29 | 0.006 |
| rrf | 0.5 | jieba | 0.483 | 0.598 | 0.460 | 0.820 | 0.162 | 0/50 | 10/11/29 | 0.003 |
| rrf | 0.5 | bigram | 0.498 | 0.612 | 0.480 | 0.820 | 0.174 | 0/50 | 13/10/27 | 0.04 |
| rrf | 0.75 | jieba | 0.503 | 0.622 | 0.500 | 0.840 | 0.170 | 0/50 | 13/8/29 | 0.02 |
| rrf | 0.75 | bigram | 0.501 | 0.631 | 0.520 | 0.800 | 0.174 | 0/50 | 10/11/29 | 0.003 |
| rrf | 1 | jieba | 0.510 | 0.632 | 0.520 | 0.860 | 0.174 | 0/50 | 13/10/27 | 0.04 |
| rrf | 1 | bigram | 0.486 | 0.596 | 0.460 | 0.800 | 0.168 | 0/50 | 9/11/30 | 0.001 |
| weights | 0 | jieba | 0.563 | 0.662 | 0.560 | 0.860 | 0.192 | 3/50 | 7/17/26 | 0.001 |
| weights | 0 | bigram | 0.546 | 0.644 | 0.520 | 0.900 | 0.190 | 1/50 | 10/13/27 | 0.008 |
| weights | 0.25 | jieba | 0.583 | 0.672 | 0.580 | 0.880 | 0.202 | 1/50 | 8/21/21 | 0.02 |
| weights | 0.25 | bigram | 0.567 | 0.661 | 0.540 | 0.900 | 0.196 | 1/50 | 12/16/22 | 0.12 |
| weights | 0.5 | jieba | 0.622 | 0.694 | 0.600 | 0.900 | 0.218 | 1/50 | – | – |
| weights | 0.5 | bigram | 0.585 | 0.666 | 0.540 | 0.920 | 0.208 | 1/50 | 11/16/23 | 0.06 |
| weights | 0.75 | jieba | 0.638 | 0.719 | 0.620 | 0.920 | 0.222 | 1/50 | 15/25/10 | 0.42 |
| weights | 0.75 | bigram | 0.577 | 0.661 | 0.520 | 0.880 | 0.204 | 2/50 | 10/18/22 | 0.05 |
| weights | 1 | jieba | 0.636 | 0.709 | 0.600 | 0.920 | 0.228 | 2/50 | 14/20/16 | 0.86 |
| weights | 1 | bigram | 0.557 | 0.624 | 0.480 | 0.880 | 0.206 | 5/50 | 11/13/26 | 0.02 |

## Segmenters compared (unit_share 0.5)

W/T/L here compares each system under another segmenter with the same system under jieba.

| system | NDCG@10 jieba | NDCG@10 bigram | bigram vs jieba (W/T/L) | p |
|---|---|---|---|---|
| file_name | 0.202 | 0.202 | 0/50/0 | 1.00 |
| file_path | 0.072 | 0.072 | 0/50/0 | 1.00 |
| section | 0.528 | 0.503 | 15/19/16 | 1.00 |
| fts | 0.422 | 0.410 | 14/16/20 | 0.39 |
| rrf | 0.483 | 0.498 | 16/25/9 | 0.23 |
| weights | 0.622 | 0.585 | 11/16/23 | 0.06 |

## NDCG@10 by question type (unit_share 0.5)

| system | howto (10) | identifier (10) | paraphrase (10) | term (10) | troubleshoot (10) |
|---|---|---|---|---|---|
| file_name (jieba) | 0.152 | 0.361 | 0.030 | 0.285 | 0.180 |
| file_name (bigram) | 0.152 | 0.361 | 0.030 | 0.285 | 0.180 |
| file_path (jieba) | 0.000 | 0.179 | 0.048 | 0.028 | 0.106 |
| file_path (bigram) | 0.000 | 0.179 | 0.048 | 0.028 | 0.106 |
| section (jieba) | 0.600 | 0.631 | 0.266 | 0.663 | 0.480 |
| section (bigram) | 0.610 | 0.622 | 0.154 | 0.673 | 0.458 |
| fts (jieba) | 0.546 | 0.622 | 0.219 | 0.469 | 0.251 |
| fts (bigram) | 0.576 | 0.559 | 0.197 | 0.470 | 0.250 |
| rrf (jieba) | 0.512 | 0.562 | 0.256 | 0.713 | 0.372 |
| rrf (bigram) | 0.559 | 0.607 | 0.247 | 0.711 | 0.365 |
| weights (jieba) | 0.729 | 0.777 | 0.275 | 0.771 | 0.556 |
| weights (bigram) | 0.732 | 0.698 | 0.260 | 0.751 | 0.487 |

## Best unit_share on this half

Highest mean NDCG@10; a tie goes to the configured value.

- section (jieba): 0.25
- section (bigram): 0.5
- fts (jieba): 0.75
- fts (bigram): 0.75
- rrf (jieba): 1
- rrf (bigram): 0.75
- weights (jieba): 0.75
- weights (bigram): 0.5

## Per question (unit_share 0.5)

Rank of the first relevant page; – means no relevant page was retrieved at all.

| id | type | file_name (jieba) | file_name (bigram) | file_path (jieba) | file_path (bigram) | section (jieba) | section (bigram) | fts (jieba) | fts (bigram) | rrf (jieba) | rrf (bigram) | weights (jieba) | weights (bigram) | question |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| q01 | term | – | – | – | – | 1 | 1 | 3 | 3 | 1 | 1 | 1 | 1 | 污点和容忍度是什么？ |
| q03 | paraphrase | – | – | – | – | 4 | 2 | 2 | 10 | 2 | 5 | 3 | 6 | 容器老是因为内存不够被系统杀掉，该怎么处理？ |
| q04 | howto | 12 | 12 | – | – | 1 | 2 | 1 | 6 | 1 | 2 | 1 | 3 | 如何给命名空间设置 CPU 和内存的总配额？ |
| q08 | troubleshoot | – | – | – | – | 3 | 2 | 1 | 2 | 3 | 3 | 1 | 1 | 容器反复重启，状态显示 CrashLoopBackOff，怎么查原因？ |
| q10 | identifier | 1 | 1 | 1 | 1 | 2 | 1 | 2 | 3 | 3 | 2 | 1 | 1 | 用 kubectl port-forward 访问集群里的应用 |
| q11 | paraphrase | – | – | – | – | 4 | 4 | 53 | 3 | 14 | 8 | 5 | 7 | 怎么让集群外面的用户访问到我部署的应用？ |
| q15 | term | 1 | 1 | – | – | 9 | 9 | 2 | 2 | 2 | 2 | 2 | 2 | ConfigMap 和 Secret 有什么区别？ |
| q16 | howto | 111 | 111 | 36 | 36 | 12 | 3 | 15 | 64 | 4 | 3 | 7 | 9 | 怎么把配置文件以文件的形式挂载进 Pod？ |
| q20 | term | 1 | 1 | – | – | 8 | 7 | 5 | 3 | 1 | 1 | 1 | 1 | 什么时候该用 StatefulSet 而不是 Deployment？ |
| q22 | howto | 2 | 2 | – | – | 1 | 1 | 2 | 1 | 2 | 2 | 1 | 1 | Job 执行完之后，怎么让它自动被清理掉？ |
| q23 | howto | 24 | 24 | – | – | 4 | 4 | 1 | 1 | 2 | 1 | 1 | 1 | 如何根据 CPU 使用率自动扩缩 Pod 的副本数？ |
| q24 | paraphrase | – | – | – | – | 88 | 125 | 136 | 97 | 90 | 118 | 101 | 94 | 访问量突然变大的时候，能不能让服务的实例数自己涨上去？ |
| q27 | howto | – | – | – | – | 2 | 1 | 3 | 3 | 15 | 14 | 3 | 1 | 怎么用网络策略限制 Pod 之间的访问？ |
| q28 | paraphrase | – | – | – | – | 5 | 10 | 183 | 114 | 64 | 45 | 96 | 15 | 只允许前端连后端数据库，别的 Pod 一律不让连，怎么做？ |
| q29 | troubleshoot | 1 | 1 | 3 | 3 | 1 | 1 | 6 | 4 | 1 | 1 | 1 | 1 | 集群里的 DNS 解析不了 Service 的名字，怎么排查？ |
| q30 | term | 12 | 12 | – | – | 1 | 1 | 6 | 6 | 2 | 2 | 2 | 2 | RBAC 里 Role 和 ClusterRole 有什么区别？ |
| q33 | howto | 142 | 142 | 155 | 155 | 2 | 1 | 10 | 2 | 7 | 3 | 3 | 1 | 用 kubeadm 搭建高可用的控制平面，要怎么做？ |
| q35 | howto | 17 | 17 | – | – | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 怎么备份和恢复 etcd 的数据？ |
| q39 | identifier | – | – | 1 | 1 | 3 | 8 | 2 | 3 | 3 | 3 | 1 | 2 | 用 kubectl logs 查看上一次崩溃的容器的日志 |
| q40 | term | 1 | 1 | 14 | 14 | 1 | 1 | 1 | 2 | 1 | 1 | 1 | 1 | Pod 的 QoS 类有哪几种，是怎么划分的？ |
| q41 | identifier | 15 | 15 | 13 | 13 | 51 | 51 | 16 | 12 | 1 | 1 | 6 | 7 | Pod 的 restartPolicy 可以设成哪几种值，各有什么区别？ |
| q44 | identifier | – | – | 1 | 1 | 2 | 2 | 1 | 2 | 13 | 31 | 1 | 2 | kubectl create、kubectl expose 这类指令式命令，怎么用来创建、更新和删除对象？ |
| q47 | identifier | – | – | – | – | 3 | 3 | 1 | 1 | 1 | 1 | 1 | 1 | 控制平面组件的 --emulated-version 参数是做什么用的？ |
| q49 | troubleshoot | 1 | 1 | – | – | 12 | 13 | 1 | 2 | 1 | 1 | 1 | 3 | StatefulSet 里有个 Pod 一直起不来，后面的 Pod 也都没有创建，怎么排查？ |
| q50 | paraphrase | – | – | – | – | 2 | 35 | 1 | 1 | 1 | 5 | 1 | 1 | 想让同一个应用的几个副本分散到不同的可用区，别全挤在一处，怎么配置？ |
| q53 | paraphrase | – | – | – | – | 13 | 32 | 49 | 117 | 16 | 49 | 24 | 66 | 想监控每个控制平面组件自己是否健康，有没有现成的指标可以直接用？ |
| q55 | howto | 1 | 1 | – | – | 1 | 3 | 2 | 2 | 1 | 1 | 1 | 2 | 怎么用 Cilium 给集群提供网络策略支持？ |
| q56 | identifier | 1 | 1 | – | – | 1 | 1 | 2 | 4 | 1 | 1 | 1 | 1 | ip-masq-agent 是做什么的，怎么配置它？ |
| q57 | troubleshoot | 1 | 1 | 2 | 2 | 1 | 5 | 4 | 5 | 1 | 1 | 1 | 1 | 用 YAML 文件创建 Secret 时报 base64 解码错误，是哪里写错了？ |
| q58 | paraphrase | 3 | 3 | 2 | 2 | 16 | 9 | 14 | 4 | 1 | 1 | 12 | 3 | 想给集群加一套自己的 API，又不想用 CRD，还有别的办法吗？ |
| q65 | term | 16 | 16 | – | – | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | kubelet 的 CPU 管理策略 none 和 static 有什么区别？ |
| q67 | troubleshoot | 8 | 8 | 2 | 2 | 1 | 1 | 2 | 1 | 1 | 1 | 1 | 1 | 给 Service 手动指定 ClusterIP 时提示这个 IP 已经被占用，怎么避免这种冲突？ |
| q69 | identifier | 18 | 18 | – | – | 1 | 1 | 1 | 1 | 2 | 1 | 1 | 1 | 怎么手动给一个 ServiceAccount 创建长期有效的 API 令牌 Secret？ |
| q70 | troubleshoot | 203 | 203 | – | – | 1 | 1 | 2 | 1 | 8 | 4 | 1 | 1 | 应用部署好了但运行不正常，先用哪些 kubectl 命令查看 Pod 和节点的情况？ |
| q73 | paraphrase | – | – | – | – | 1 | 3 | 3 | 4 | 4 | 2 | 8 | 3 | 前端程序要调用后端的接口，在集群里该怎么让它找到并连上后端？ |
| q74 | identifier | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | kubectl debug node 怎么用来进入节点排查问题？ |
| q75 | troubleshoot | – | – | 190 | 190 | 5 | 6 | 4 | 2 | 11 | 17 | 6 | 3 | 升级 Kubernetes 之后，原来的 YAML 报错说找不到对应的 API 版本，怎么办？ |
| q76 | howto | 1 | 1 | – | – | 1 | 3 | 1 | 1 | 1 | 1 | 1 | 1 | 怎么在 Kubernetes 上部署一个 ZooKeeper 集群？ |
| q77 | term | – | – | – | – | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 混合版本代理是什么，解决什么问题？ |
| q80 | paraphrase | – | – | – | – | 5 | 18 | 71 | 79 | 28 | 43 | 25 | 34 | 集群里的服务之间想用 HTTPS 通信，证书能让 Kubernetes 帮忙签发吗？ |
| q82 | troubleshoot | 75 | 75 | – | – | 1 | 1 | 163 | 138 | 56 | 50 | 2 | 6 | kubectl 连不上集群，一直报连接被拒绝或者超时，怎么排查？ |
| q83 | identifier | 1 | 1 | – | – | 1 | 1 | 1 | 1 | 2 | 2 | 1 | 1 | Pod 里的 ephemeral 卷（通用临时卷）怎么用，它和 emptyDir 有什么不同？ |
| q84 | paraphrase | 9 | 9 | – | – | 2 | 5 | 1 | 1 | 1 | 1 | 1 | 1 | 跑低延迟的计算任务时，想让分到的 CPU 和加速卡都在同一个 NUMA 节点上，kubelet 能做到吗？ |
| q86 | term | 47 | 47 | 142 | 142 | 1 | 1 | 6 | 2 | 3 | 1 | 3 | 1 | kubeadm init 的各个阶段（phase）是什么，能不能只执行其中一部分？ |
| q92 | troubleshoot | 5 | 5 | 118 | 118 | 13 | 22 | 23 | 9 | 3 | 2 | 8 | 10 | Pod 状态一直显示 Init:0/2，卡在初始化阶段，怎么排查？ |
| q94 | term | – | – | – | – | 1 | 1 | 11 | 80 | 3 | 18 | 1 | 3 | Kubernetes 的控制面和工作节点各自要用到哪些端口和协议？ |
| q95 | howto | – | – | – | – | 1 | 1 | 2 | 1 | 1 | 1 | 1 | 1 | 怎么限制容器里的程序只能使用必要的系统调用？ |
| q96 | identifier | 1 | 1 | – | – | 1 | 1 | 2 | 4 | 1 | 1 | 2 | 2 | LimitRange 的 default 和 defaultRequest 怎么写，才能给没声明资源的容器设上默认的 CPU 请求和限制？ |
| q99 | troubleshoot | 4 | 4 | – | – | 1 | 1 | 82 | 34 | 6 | 5 | 4 | 3 | Pod 被别的 Pod 抢占后赶走了，这是什么机制，怎么避免？ |
| q100 | term | 1 | 1 | 4 | 4 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 编组调度（Gang Scheduling）是什么？ |
