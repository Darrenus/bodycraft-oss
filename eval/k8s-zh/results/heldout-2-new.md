# Evaluation: heldout half

- date: 2026-12-07
- labels: `eval/k8s-zh/questions.md`, digest `32160490d331d99a`; 30 questions in this half
- subset: only the questions added after `split.json`; the rest of this half is left out
- split: `eval/k8s-zh/split-2.json`, seed 20261207; extends `split.json` (digest `b4cad2cf01d023e5`)
- index: `data/k8s-zh.db`, 1697 files
- weights: `config/strategy_weights.json`, digest `68304e49e44b5c6d`; configured unit_share 0.5, segmenter jieba; compared: jieba, bigram

Held-out half: these are the numbers to report. Nothing is to be chosen from them.

NDCG@10 is the objective; MRR, Hit@1, Hit@10 and P@10 are tripwires. ties@1 counts questions whose first place was shared and then broken by path. W/T/L compares each system's NDCG@10 question by question with the configured weights at unit_share 0.5 and segmenter jieba: on a few dozen questions, a gap in the means that rests on two or three questions is not a finding. p is a two-sided sign test on the wins and losses, ties left out; with many rows, some small p values are expected by chance.

| system | unit_share | segmenter | NDCG@10 | MRR | Hit@1 | Hit@10 | P@10 | ties@1 | W/T/L | p |
|---|---|---|---|---|---|---|---|---|---|---|
| file_name | – | jieba | 0.168 | 0.245 | 0.167 | 0.433 | 0.067 | 20/30 | 1/4/25 | < 0.001 |
| file_name | – | bigram | 0.168 | 0.245 | 0.167 | 0.433 | 0.067 | 20/30 | 1/4/25 | < 0.001 |
| file_path | – | jieba | 0.037 | 0.057 | 0.000 | 0.133 | 0.017 | 18/30 | 0/4/26 | < 0.001 |
| file_path | – | bigram | 0.037 | 0.057 | 0.000 | 0.133 | 0.017 | 18/30 | 0/4/26 | < 0.001 |
| section | 0 | jieba | 0.487 | 0.600 | 0.467 | 0.800 | 0.160 | 3/30 | 5/6/19 | 0.007 |
| section | 0 | bigram | 0.455 | 0.599 | 0.467 | 0.733 | 0.137 | 5/30 | 5/5/20 | 0.004 |
| section | 0.25 | jieba | 0.492 | 0.594 | 0.467 | 0.833 | 0.160 | 2/30 | 5/6/19 | 0.007 |
| section | 0.25 | bigram | 0.471 | 0.613 | 0.500 | 0.767 | 0.140 | 4/30 | 5/5/20 | 0.004 |
| section | 0.5 | jieba | 0.496 | 0.595 | 0.467 | 0.800 | 0.157 | 2/30 | 5/7/18 | 0.01 |
| section | 0.5 | bigram | 0.478 | 0.630 | 0.533 | 0.767 | 0.140 | 4/30 | 5/5/20 | 0.004 |
| section | 0.75 | jieba | 0.505 | 0.635 | 0.533 | 0.767 | 0.153 | 1/30 | 5/8/17 | 0.02 |
| section | 0.75 | bigram | 0.473 | 0.614 | 0.533 | 0.767 | 0.137 | 4/30 | 4/5/21 | < 0.001 |
| section | 1 | jieba | 0.509 | 0.636 | 0.567 | 0.767 | 0.153 | 11/30 | 5/8/17 | 0.02 |
| section | 1 | bigram | 0.472 | 0.604 | 0.533 | 0.767 | 0.133 | 12/30 | 4/6/20 | 0.002 |
| fts | 0 | jieba | 0.420 | 0.541 | 0.367 | 0.867 | 0.150 | 12/30 | 5/4/21 | 0.002 |
| fts | 0 | bigram | 0.421 | 0.517 | 0.367 | 0.867 | 0.150 | 6/30 | 4/6/20 | 0.002 |
| fts | 0.25 | jieba | 0.459 | 0.563 | 0.400 | 0.867 | 0.167 | 2/30 | 6/5/19 | 0.01 |
| fts | 0.25 | bigram | 0.435 | 0.527 | 0.400 | 0.833 | 0.157 | 2/30 | 6/5/19 | 0.01 |
| fts | 0.5 | jieba | 0.473 | 0.580 | 0.400 | 0.867 | 0.173 | 2/30 | 7/5/18 | 0.04 |
| fts | 0.5 | bigram | 0.470 | 0.546 | 0.400 | 0.833 | 0.167 | 1/30 | 8/4/18 | 0.08 |
| fts | 0.75 | jieba | 0.481 | 0.575 | 0.400 | 0.833 | 0.177 | 2/30 | 8/4/18 | 0.08 |
| fts | 0.75 | bigram | 0.499 | 0.598 | 0.467 | 0.800 | 0.167 | 2/30 | 8/4/18 | 0.08 |
| fts | 1 | jieba | 0.515 | 0.633 | 0.500 | 0.867 | 0.180 | 5/30 | 9/4/17 | 0.17 |
| fts | 1 | bigram | 0.507 | 0.631 | 0.533 | 0.800 | 0.170 | 8/30 | 9/4/17 | 0.17 |
| rrf | 0 | jieba | 0.492 | 0.577 | 0.467 | 0.800 | 0.173 | 0/30 | 3/9/18 | 0.001 |
| rrf | 0 | bigram | 0.492 | 0.629 | 0.533 | 0.800 | 0.160 | 0/30 | 3/8/19 | < 0.001 |
| rrf | 0.25 | jieba | 0.490 | 0.570 | 0.467 | 0.800 | 0.177 | 0/30 | 3/10/17 | 0.003 |
| rrf | 0.25 | bigram | 0.475 | 0.582 | 0.467 | 0.800 | 0.167 | 1/30 | 2/8/20 | < 0.001 |
| rrf | 0.5 | jieba | 0.493 | 0.571 | 0.467 | 0.800 | 0.177 | 0/30 | 3/9/18 | 0.001 |
| rrf | 0.5 | bigram | 0.481 | 0.567 | 0.433 | 0.800 | 0.170 | 0/30 | 2/9/19 | < 0.001 |
| rrf | 0.75 | jieba | 0.485 | 0.556 | 0.433 | 0.767 | 0.173 | 0/30 | 3/8/19 | < 0.001 |
| rrf | 0.75 | bigram | 0.486 | 0.560 | 0.433 | 0.833 | 0.170 | 0/30 | 2/9/19 | < 0.001 |
| rrf | 1 | jieba | 0.494 | 0.566 | 0.433 | 0.767 | 0.173 | 0/30 | 3/9/18 | 0.001 |
| rrf | 1 | bigram | 0.484 | 0.578 | 0.467 | 0.800 | 0.163 | 0/30 | 2/9/19 | < 0.001 |
| weights | 0 | jieba | 0.562 | 0.695 | 0.600 | 0.833 | 0.187 | 0/30 | 8/11/11 | 0.65 |
| weights | 0 | bigram | 0.550 | 0.680 | 0.600 | 0.833 | 0.177 | 0/30 | 8/9/13 | 0.38 |
| weights | 0.25 | jieba | 0.586 | 0.720 | 0.633 | 0.867 | 0.193 | 0/30 | 7/14/9 | 0.80 |
| weights | 0.25 | bigram | 0.558 | 0.677 | 0.567 | 0.867 | 0.180 | 0/30 | 6/12/12 | 0.24 |
| weights | 0.5 | jieba | 0.601 | 0.718 | 0.633 | 0.867 | 0.197 | 0/30 | – | – |
| weights | 0.5 | bigram | 0.571 | 0.686 | 0.600 | 0.867 | 0.187 | 0/30 | 6/13/11 | 0.33 |
| weights | 0.75 | jieba | 0.609 | 0.713 | 0.633 | 0.933 | 0.207 | 0/30 | 8/17/5 | 0.58 |
| weights | 0.75 | bigram | 0.574 | 0.689 | 0.600 | 0.867 | 0.187 | 0/30 | 7/12/11 | 0.48 |
| weights | 1 | jieba | 0.601 | 0.710 | 0.633 | 0.900 | 0.200 | 2/30 | 6/16/8 | 0.79 |
| weights | 1 | bigram | 0.561 | 0.664 | 0.567 | 0.833 | 0.177 | 0/30 | 7/11/12 | 0.36 |

## Segmenters compared (unit_share 0.5)

W/T/L here compares each system under another segmenter with the same system under jieba.

| system | NDCG@10 jieba | NDCG@10 bigram | bigram vs jieba (W/T/L) | p |
|---|---|---|---|---|
| file_name | 0.168 | 0.168 | 0/30/0 | 1.00 |
| file_path | 0.037 | 0.037 | 0/30/0 | 1.00 |
| section | 0.496 | 0.478 | 4/15/11 | 0.12 |
| fts | 0.473 | 0.470 | 8/12/10 | 0.81 |
| rrf | 0.493 | 0.481 | 8/15/7 | 1.00 |
| weights | 0.601 | 0.571 | 6/13/11 | 0.33 |

## NDCG@10 by question type (unit_share 0.5)

| system | howto (3) | identifier (8) | paraphrase (6) | term (6) | troubleshoot (7) |
|---|---|---|---|---|---|
| file_name (jieba) | 0.089 | 0.179 | 0.114 | 0.316 | 0.111 |
| file_name (bigram) | 0.089 | 0.179 | 0.114 | 0.316 | 0.111 |
| file_path (jieba) | 0.165 | 0.043 | 0.047 | 0.000 | 0.000 |
| file_path (bigram) | 0.165 | 0.043 | 0.047 | 0.000 | 0.000 |
| section (jieba) | 0.594 | 0.600 | 0.229 | 0.750 | 0.347 |
| section (bigram) | 0.557 | 0.558 | 0.207 | 0.826 | 0.287 |
| fts (jieba) | 0.320 | 0.678 | 0.406 | 0.547 | 0.299 |
| fts (bigram) | 0.358 | 0.716 | 0.325 | 0.581 | 0.268 |
| rrf (jieba) | 0.277 | 0.613 | 0.317 | 0.707 | 0.415 |
| rrf (bigram) | 0.310 | 0.610 | 0.301 | 0.704 | 0.369 |
| weights (jieba) | 0.442 | 0.765 | 0.473 | 0.801 | 0.420 |
| weights (bigram) | 0.519 | 0.735 | 0.375 | 0.788 | 0.387 |

## Per question (unit_share 0.5)

Rank of the first relevant page; – means no relevant page was retrieved at all.

| id | type | file_name (jieba) | file_name (bigram) | file_path (jieba) | file_path (bigram) | section (jieba) | section (bigram) | fts (jieba) | fts (bigram) | rrf (jieba) | rrf (bigram) | weights (jieba) | weights (bigram) | question |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| q42 | identifier | – | – | – | – | 4 | 8 | 2 | 4 | 5 | 5 | 3 | 6 | 怎么用 CertificateSigningRequest 给新用户签发访问集群的客户端证书？ |
| q43 | troubleshoot | 136 | 136 | 147 | 147 | 4 | 2 | 6 | 10 | 5 | 3 | 5 | 5 | kubeadm init 执行到一半失败了，想把这台机器恢复干净再重来，怎么做？ |
| q45 | troubleshoot | – | – | – | – | – | – | 103 | 204 | 338 | 479 | 149 | 252 | 持久卷底层的存储出了故障，Kubernetes 能发现并报告出来吗？ |
| q46 | troubleshoot | – | – | – | – | 31 | 115 | 10 | 7 | 59 | 58 | 14 | 11 | 有台节点突然宕机了，上面运行的 Pod 会被自动转移到别的节点吗？ |
| q48 | identifier | 14 | 14 | 59 | 59 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 怎么用 LimitRange 给命名空间里的容器设置 CPU 的 min 和 max？ |
| q51 | troubleshoot | 1 | 1 | – | – | 1 | 1 | 2 | 2 | 1 | 1 | 1 | 1 | 改了 ConfigMap 里的 Redis 配置，可 Redis 用的还是旧配置，怎么回事？ |
| q52 | identifier | – | – | 15 | 15 | 2 | 2 | 1 | 1 | 4 | 3 | 1 | 1 | kubectl get pods -l 的标签选择算符怎么写，比如选出 environment 为 production 或 qa 的 Pod？ |
| q54 | term | – | – | – | – | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 什么是卷的绑定挂载选项，有什么用？ |
| q59 | term | – | – | – | – | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 调度器性能调优里说的节点打分阈值是什么意思？ |
| q60 | troubleshoot | 12 | 12 | – | – | 2 | 2 | 1 | 1 | 1 | 2 | 1 | 1 | 集群里的 DNS 查询延迟很高，还时不时超时，有什么办法改善？ |
| q61 | identifier | 5 | 5 | – | – | 2 | 2 | 2 | 2 | 1 | 1 | 1 | 1 | kube-proxy 的 iptables 模式和 IPVS 模式有什么区别？ |
| q62 | paraphrase | 6 | 6 | – | – | 10 | 17 | 2 | 1 | 6 | 6 | 2 | 2 | 一组 Pod 之间通信很频繁，想让它们一起调度到同一个机架上，能做到吗？ |
| q63 | howto | 7 | 7 | 43 | 43 | 3 | 13 | 7 | 15 | 3 | 3 | 2 | 4 | 怎么给整个集群的 Pod 安全标准设一个默认级别，同时豁免某些命名空间？ |
| q64 | paraphrase | – | – | 3 | 3 | 4 | 5 | 1 | 4 | 1 | 1 | 1 | 1 | 集群里既有 Linux 机器也有 Windows 机器，怎么保证 Windows 程序不会被分到 Linux 机器上？ |
| q66 | identifier | 1 | 1 | – | – | 2 | 3 | 1 | 1 | 1 | 1 | 1 | 1 | PVC 的 dataSource 字段怎么用来克隆一个已有的卷？ |
| q68 | term | 2 | 2 | – | – | 1 | 1 | 22 | 31 | 2 | 3 | 1 | 3 | Windows 节点上的 Secret 数据是怎么存放的，有什么安全隐患？ |
| q71 | paraphrase | 1 | 1 | – | – | 53 | 50 | 12 | 19 | 2 | 4 | 2 | 27 | 应用的配置是放进 ConfigMap 好，还是干脆自己定义一种新的资源类型？ |
| q72 | term | 4 | 4 | – | – | 1 | 1 | 2 | 2 | 1 | 1 | 1 | 1 | 安全的 sysctl 和非安全的 sysctl 有什么区别？ |
| q78 | identifier | 2 | 2 | 3 | 3 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 怎么用 GMSACredentialSpec 给 Windows Pod 配置组管理的服务账号（GMSA）？ |
| q79 | troubleshoot | 11 | 11 | 12 | 12 | 1 | 1 | 2 | 2 | 1 | 1 | 1 | 1 | Pod 里的程序读到的主机名不是完整域名（FQDN），怎么让它返回 FQDN？ |
| q81 | term | – | – | – | – | 14 | 1 | 3 | 5 | 51 | 31 | 11 | 2 | Kubernetes 里有哪几种代理，kubectl proxy 和 kube-proxy 有什么不同？ |
| q85 | identifier | – | – | – | – | 1 | 1 | 2 | 1 | 1 | 1 | 1 | 1 | 怎么用 telepresence 把集群里服务的流量转到本机，在本地调试？ |
| q87 | troubleshoot | – | – | 186 | 186 | 37 | 66 | 9 | 21 | 53 | 70 | 15 | 17 | Pod 里的程序调用 Kubernetes API 被拒绝了，要怎么给它配一个有权限的身份？ |
| q88 | paraphrase | 1 | 1 | – | – | 1 | 1 | 1 | 5 | 4 | 1 | 1 | 1 | 新建的 PVC 能不能一创建出来就带着现成的数据，而不是一块空盘？ |
| q89 | term | 1 | 1 | – | – | 1 | 1 | 2 | 2 | 1 | 1 | 1 | 1 | 节点上可以开启交换内存（swap）吗，开了有什么风险？ |
| q90 | howto | – | – | 45 | 45 | 2 | 1 | 14 | 5 | 25 | 15 | 10 | 4 | 节点上装了 Kubernetes 不认识的特殊硬件，怎么把它作为资源发布出来，让 Pod 可以申请？ |
| q91 | identifier | 8 | 8 | 2 | 2 | 1 | 1 | 1 | 1 | 4 | 3 | 1 | 1 | 用 kubectl scale 扩缩 StatefulSet 时，Pod 按什么顺序创建和删除？ |
| q93 | paraphrase | 18 | 18 | – | – | 1 | 1 | 1 | 1 | 1 | 2 | 1 | 1 | Secret 存在 etcd 里是不是明文，能不能用云厂商的密钥服务来加密？ |
| q97 | paraphrase | – | – | – | – | 37 | 19 | 3 | 3 | 28 | 12 | 6 | 5 | 控制器跑了多个副本，怎么保证同一时刻只有一个副本在真正干活？ |
| q98 | howto | 7 | 7 | 3 | 3 | 1 | 1 | 1 | 1 | 3 | 2 | 1 | 1 | 怎么让一个 Job 的多个 Pod 从同一个任务队列里取活，并行处理？ |
