# Evaluation: heldout half

- date: 2026-12-08
- labels: `eval/k8s-zh/questions.md`, digest `32160490d331d99a`; 49 questions in this half
- split: `eval/k8s-zh/split-2.json`, seed 20261207; extends `split.json` (digest `b4cad2cf01d023e5`)
- index: `data/k8s-zh.db`, 1697 files
- weights: `config/strategy_weights.json`, digest `68304e49e44b5c6d`; configured unit_share 0.5, segmenter jieba
- vectors: `BAAI/bge-small-zh-v1.5@7999e1d3359715c523056ef9478215996d62a620`, 17574 chunks, top 100 files per question; question form instruction
- other weights: `searched-vector` = `eval/k8s-zh/search/vector-best.json` (digest `5c0a44186660a9d8`, unit_share 0.75, vector on); `searched-literal` = `eval/k8s-zh/search/literal-best.json` (digest `1751384d5beadea2`, unit_share 0.75, vector off); `vector-seed1` = `eval/k8s-zh/search/vector-seed1.json` (digest `eab16c3e2c53d442`, unit_share 1, vector on); `vector-seed2` = `eval/k8s-zh/search/vector-seed2.json` (digest `5c0a44186660a9d8`, unit_share 0.75, vector on); `vector-seed3` = `eval/k8s-zh/search/vector-seed3.json` (digest `4cb98790cf5c896f`, unit_share 0.75, vector on); `vector-seed4` = `eval/k8s-zh/search/vector-seed4.json` (digest `c36ae4cc9dae0997`, unit_share 0.5, vector on); `vector-seed5` = `eval/k8s-zh/search/vector-seed5.json` (digest `79845d8a92007b6b`, unit_share 0.5, vector on); `literal-seed1` = `eval/k8s-zh/search/literal-seed1.json` (digest `84a936b020dc2803`, unit_share 0.75, vector off); `literal-seed2` = `eval/k8s-zh/search/literal-seed2.json` (digest `1751384d5beadea2`, unit_share 0.75, vector off); `literal-seed3` = `eval/k8s-zh/search/literal-seed3.json` (digest `1a40f875fcfe3335`, unit_share 0.75, vector off); `literal-seed4` = `eval/k8s-zh/search/literal-seed4.json` (digest `45dd53ffd90c01af`, unit_share 0.75, vector off); `literal-seed5` = `eval/k8s-zh/search/literal-seed5.json` (digest `305083d64ff02a9b`, unit_share 0.75, vector off)

Held-out half: these are the numbers to report. Nothing is to be chosen from them.

NDCG@10 is the objective; MRR, Hit@1, Hit@10 and P@10 are tripwires. ties@1 counts questions whose first place was shared and then broken by path. W/T/L compares each system's NDCG@10 question by question with the configured weights at unit_share 0.5: on a few dozen questions, a gap in the means that rests on two or three questions is not a finding. p is a two-sided sign test on the wins and losses, ties left out; with many rows, some small p values are expected by chance.

| system | unit_share | NDCG@10 | MRR | Hit@1 | Hit@10 | P@10 | ties@1 | W/T/L | p |
|---|---|---|---|---|---|---|---|---|---|
| file_name | – | 0.159 | 0.229 | 0.163 | 0.367 | 0.057 | 28/49 | 3/5/41 | < 0.001 |
| file_path | – | 0.029 | 0.058 | 0.020 | 0.102 | 0.012 | 23/49 | 0/5/44 | < 0.001 |
| section | 0.5 | 0.498 | 0.590 | 0.469 | 0.796 | 0.163 | 4/49 | 10/10/29 | 0.003 |
| section | 0.75 | 0.507 | 0.614 | 0.510 | 0.776 | 0.163 | 3/49 | 10/11/28 | 0.005 |
| section | 1 | 0.519 | 0.625 | 0.551 | 0.776 | 0.167 | 17/49 | 8/12/29 | < 0.001 |
| fts | 0.5 | 0.449 | 0.545 | 0.388 | 0.837 | 0.169 | 10/49 | 11/6/32 | 0.002 |
| fts | 0.75 | 0.469 | 0.552 | 0.388 | 0.837 | 0.182 | 10/49 | 12/5/32 | 0.004 |
| fts | 1 | 0.480 | 0.589 | 0.449 | 0.857 | 0.180 | 17/49 | 12/5/32 | 0.004 |
| vector | – | 0.569 | 0.666 | 0.571 | 0.816 | 0.188 | 0/49 | 20/5/24 | 0.65 |
| rrf | 0.5 | 0.492 | 0.542 | 0.388 | 0.816 | 0.188 | 0/49 | 7/12/30 | < 0.001 |
| rrf | 0.75 | 0.501 | 0.558 | 0.408 | 0.816 | 0.192 | 1/49 | 8/12/29 | < 0.001 |
| rrf | 1 | 0.502 | 0.573 | 0.429 | 0.796 | 0.186 | 0/49 | 7/12/30 | < 0.001 |
| weights | 0.5 | 0.606 | 0.688 | 0.571 | 0.898 | 0.212 | 1/49 | – | – |
| weights | 0.75 | 0.620 | 0.701 | 0.592 | 0.939 | 0.220 | 1/49 | 15/28/6 | 0.08 |
| weights | 1 | 0.609 | 0.683 | 0.571 | 0.918 | 0.216 | 3/49 | 15/23/11 | 0.56 |
| weights+vector | 0.5 | 0.657 | 0.746 | 0.673 | 0.918 | 0.220 | 0/49 | 26/7/16 | 0.16 |
| weights+vector | 0.75 | 0.654 | 0.733 | 0.653 | 0.918 | 0.220 | 0/49 | 25/6/18 | 0.36 |
| weights+vector | 1 | 0.651 | 0.731 | 0.653 | 0.918 | 0.218 | 0/49 | 26/6/17 | 0.22 |
| weights:literal-seed1 | – | 0.624 | 0.704 | 0.612 | 0.898 | 0.218 | 1/49 | 16/21/12 | 0.57 |
| weights:literal-seed2 | – | 0.618 | 0.709 | 0.612 | 0.898 | 0.214 | 1/49 | 16/19/14 | 0.86 |
| weights:literal-seed3 | – | 0.623 | 0.719 | 0.633 | 0.898 | 0.216 | 1/49 | 17/22/10 | 0.25 |
| weights:literal-seed4 | – | 0.618 | 0.714 | 0.612 | 0.898 | 0.214 | 1/49 | 15/22/12 | 0.70 |
| weights:literal-seed5 | – | 0.623 | 0.721 | 0.633 | 0.898 | 0.216 | 1/49 | 18/22/9 | 0.12 |
| weights:searched-literal | – | 0.618 | 0.709 | 0.612 | 0.898 | 0.214 | 1/49 | 16/19/14 | 0.86 |
| weights:searched-vector | – | 0.676 | 0.739 | 0.633 | 0.939 | 0.241 | 0/49 | 27/13/9 | 0.004 |
| weights:vector-seed1 | – | 0.679 | 0.760 | 0.694 | 0.980 | 0.235 | 0/49 | 29/11/9 | 0.002 |
| weights:vector-seed2 | – | 0.676 | 0.739 | 0.633 | 0.939 | 0.241 | 0/49 | 27/13/9 | 0.004 |
| weights:vector-seed3 | – | 0.666 | 0.737 | 0.653 | 0.980 | 0.231 | 0/49 | 28/12/9 | 0.003 |
| weights:vector-seed4 | – | 0.659 | 0.719 | 0.612 | 0.918 | 0.235 | 0/49 | 26/12/11 | 0.02 |
| weights:vector-seed5 | – | 0.664 | 0.725 | 0.612 | 0.959 | 0.235 | 0/49 | 27/11/11 | 0.01 |

## Rank fusion over chosen paths

Each row fuses only the paths it names (segmenter jieba); W/T/L and p compare it with the configured weights, as above.

| paths | unit_share | NDCG@10 | MRR | Hit@1 | Hit@10 | P@10 | W/T/L | p |
|---|---|---|---|---|---|---|---|---|
| section+fts | 0.5 | 0.548 | 0.617 | 0.490 | 0.878 | 0.196 | 11/11/27 | 0.01 |
| section+fts | 0.75 | 0.570 | 0.642 | 0.490 | 0.898 | 0.206 | 16/11/22 | 0.42 |
| section+fts | 1 | 0.585 | 0.681 | 0.571 | 0.878 | 0.200 | 17/10/22 | 0.52 |
| section+fts+vector | 0.5 | 0.635 | 0.736 | 0.612 | 0.939 | 0.214 | 20/10/19 | 1.00 |
| section+fts+vector | 0.75 | 0.647 | 0.743 | 0.653 | 0.939 | 0.220 | 23/7/19 | 0.64 |
| section+fts+vector | 1 | 0.654 | 0.769 | 0.694 | 0.959 | 0.224 | 26/8/15 | 0.12 |

## Pairs compared

Each row compares two systems named before the run (segmenter jieba): W/T/L counts the questions on which the first scored a higher, equal or lower NDCG@10 than the second.

| first | second | NDCG@10 first | NDCG@10 second | W/T/L | p |
|---|---|---|---|---|---|
| weights:searched-vector | rrf:section+fts+vector u=1 | 0.676 | 0.654 | 26/7/16 | 0.16 |
| weights:searched-vector | weights u=0.5 | 0.676 | 0.606 | 27/13/9 | 0.004 |
| weights:searched-literal | rrf:section+fts u=1 | 0.618 | 0.585 | 27/9/13 | 0.04 |
| weights:searched-literal | weights u=0.5 | 0.618 | 0.606 | 16/19/14 | 0.86 |

## NDCG@10 by question type (unit_share 0.5)

| system | howto (10) | identifier (10) | paraphrase (10) | term (10) | troubleshoot (9) |
|---|---|---|---|---|---|
| file_name | 0.125 | 0.175 | 0.069 | 0.334 | 0.087 |
| file_path | 0.049 | 0.066 | 0.028 | 0.000 | 0.000 |
| section | 0.539 | 0.564 | 0.200 | 0.757 | 0.423 |
| fts | 0.312 | 0.708 | 0.426 | 0.456 | 0.332 |
| vector | 0.612 | 0.697 | 0.319 | 0.827 | 0.371 |
| rrf | 0.404 | 0.611 | 0.294 | 0.733 | 0.413 |
| weights | 0.514 | 0.760 | 0.452 | 0.777 | 0.519 |
| weights+vector | 0.653 | 0.760 | 0.417 | 0.877 | 0.568 |
| weights:literal-seed1 | 0.582 | 0.772 | 0.408 | 0.818 | 0.529 |
| weights:literal-seed2 | 0.557 | 0.769 | 0.421 | 0.812 | 0.522 |
| weights:literal-seed3 | 0.569 | 0.773 | 0.433 | 0.812 | 0.519 |
| weights:literal-seed4 | 0.533 | 0.783 | 0.435 | 0.812 | 0.518 |
| weights:literal-seed5 | 0.563 | 0.775 | 0.440 | 0.812 | 0.518 |
| weights:searched-literal | 0.557 | 0.769 | 0.421 | 0.812 | 0.522 |
| weights:searched-vector | 0.679 | 0.820 | 0.446 | 0.851 | 0.576 |
| weights:vector-seed1 | 0.648 | 0.807 | 0.482 | 0.886 | 0.562 |
| weights:vector-seed2 | 0.679 | 0.820 | 0.446 | 0.851 | 0.576 |
| weights:vector-seed3 | 0.621 | 0.811 | 0.461 | 0.855 | 0.570 |
| weights:vector-seed4 | 0.659 | 0.804 | 0.427 | 0.828 | 0.567 |
| weights:vector-seed5 | 0.640 | 0.795 | 0.457 | 0.847 | 0.571 |

## Per question (unit_share 0.5)

Rank of the first relevant page; – means no relevant page was retrieved at all.

| id | type | file_name | file_path | section | fts | vector | rrf | weights | weights+vector | weights:literal-seed1 | weights:literal-seed2 | weights:literal-seed3 | weights:literal-seed4 | weights:literal-seed5 | weights:searched-literal | weights:searched-vector | weights:vector-seed1 | weights:vector-seed2 | weights:vector-seed3 | weights:vector-seed4 | weights:vector-seed5 | question |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| q02 | howto | 2 | 24 | 4 | 8 | 1 | 4 | 5 | 1 | 2 | 2 | 2 | 2 | 2 | 2 | 2 | 1 | 2 | 2 | 2 | 2 | 怎么让 Pod 只运行在指定的几台节点上？ |
| q05 | identifier | 3 | 1 | 1 | 1 | 1 | 2 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | kubectl drain 怎么安全地清空一个节点？ |
| q06 | paraphrase | – | – | 70 | 5 | 17 | 11 | 8 | 11 | 8 | 5 | 5 | 5 | 4 | 5 | 4 | 5 | 4 | 7 | 6 | 6 | 节点维护的时候，怎样保证应用至少还有几个副本在运行？ |
| q07 | troubleshoot | 15 | 13 | 2 | 2 | 2 | 2 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | Pod 一直处于 Pending 状态，怎么排查？ |
| q09 | howto | – | – | 3 | 23 | 1 | 7 | 9 | 1 | 5 | 5 | 5 | 5 | 5 | 5 | 2 | 2 | 2 | 2 | 2 | 2 | 怎么进入正在运行的容器里执行命令？ |
| q12 | term | 1 | – | 1 | 10 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | Ingress 和 Ingress 控制器有什么区别？ |
| q13 | howto | – | – | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 如何配置存活探针和就绪探针？ |
| q14 | paraphrase | – | – | 6 | 1 | 1 | 2 | 2 | 1 | 2 | 2 | 1 | 2 | 1 | 2 | 2 | 1 | 2 | 1 | 2 | 2 | 应用启动很慢，健康检查总在它准备好之前就把它重启了，怎么办？ |
| q17 | howto | – | – | 1 | 2 | 1 | 2 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 如何从私有镜像仓库拉取镜像？ |
| q18 | howto | 1 | – | 1 | 3 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | Deployment 更新出问题了，怎么回滚到上一个版本？ |
| q19 | identifier | – | – | – | 1 | 2 | 2 | 2 | 2 | 2 | 2 | 2 | 2 | 2 | 2 | 2 | 2 | 2 | 2 | 2 | 2 | maxSurge 和 maxUnavailable 分别是什么意思？ |
| q21 | paraphrase | – | – | 1 | 1 | 17 | 2 | 1 | 8 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 想让一个任务每天凌晨自动跑一次，怎么配置？ |
| q25 | term | – | – | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 持久卷有哪几种访问模式？ |
| q26 | howto | – | – | 2 | 13 | 1 | 5 | 2 | 1 | 3 | 3 | 3 | 3 | 3 | 3 | 1 | 1 | 1 | 1 | 1 | 1 | 如何修改集群默认的 StorageClass？ |
| q31 | howto | – | – | 93 | 5 | 29 | 17 | 7 | 19 | 6 | 6 | 6 | 6 | 6 | 6 | 8 | 7 | 8 | 10 | 9 | 8 | 怎么让容器以非 root 用户运行？ |
| q34 | troubleshoot | 145 | 162 | 1 | 8 | 4 | 7 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | kubeadm 集群的证书过期了，怎么续期？ |
| q36 | term | 1 | – | 1 | 19 | 1 | 1 | 2 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | Init 容器有什么用？ |
| q37 | term | – | – | 4 | 1 | 1 | 2 | 2 | 1 | 2 | 2 | 2 | 2 | 2 | 2 | 2 | 1 | 2 | 2 | 2 | 2 | 边车容器和普通容器有什么不同？ |
| q38 | paraphrase | – | – | 32 | 16 | 5 | 28 | 13 | 4 | 28 | 38 | 29 | 34 | 32 | 38 | 13 | 10 | 13 | 8 | 12 | 5 | 节点磁盘快满了，上面的 Pod 被赶走了，这是什么机制？ |
| q42 | identifier | – | – | 4 | 2 | 1 | 5 | 3 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 怎么用 CertificateSigningRequest 给新用户签发访问集群的客户端证书？ |
| q43 | troubleshoot | 136 | 147 | 4 | 6 | 5 | 5 | 5 | 4 | 7 | 5 | 5 | 7 | 5 | 5 | 5 | 5 | 5 | 4 | 3 | 4 | kubeadm init 执行到一半失败了，想把这台机器恢复干净再重来，怎么做？ |
| q45 | troubleshoot | – | – | – | 103 | 42 | 338 | 149 | 62 | 183 | 162 | 161 | 169 | 151 | 162 | 122 | 100 | 122 | 83 | 115 | 121 | 持久卷底层的存储出了故障，Kubernetes 能发现并报告出来吗？ |
| q46 | troubleshoot | – | – | 31 | 10 | 3 | 59 | 14 | 3 | 21 | 24 | 18 | 16 | 17 | 24 | 3 | 4 | 3 | 4 | 4 | 3 | 有台节点突然宕机了，上面运行的 Pod 会被自动转移到别的节点吗？ |
| q48 | identifier | 14 | 59 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 怎么用 LimitRange 给命名空间里的容器设置 CPU 的 min 和 max？ |
| q51 | troubleshoot | 1 | – | 1 | 2 | 2 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 改了 ConfigMap 里的 Redis 配置，可 Redis 用的还是旧配置，怎么回事？ |
| q52 | identifier | – | 15 | 2 | 1 | 6 | 4 | 1 | 2 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | kubectl get pods -l 的标签选择算符怎么写，比如选出 environment 为 production 或 qa 的 Pod？ |
| q54 | term | – | – | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 什么是卷的绑定挂载选项，有什么用？ |
| q59 | term | – | – | 1 | 1 | 2 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 调度器性能调优里说的节点打分阈值是什么意思？ |
| q60 | troubleshoot | 12 | – | 2 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 集群里的 DNS 查询延迟很高，还时不时超时，有什么办法改善？ |
| q61 | identifier | 5 | – | 2 | 2 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 2 | 2 | kube-proxy 的 iptables 模式和 IPVS 模式有什么区别？ |
| q62 | paraphrase | 6 | – | 10 | 2 | 39 | 6 | 2 | 24 | 2 | 2 | 2 | 2 | 2 | 2 | 3 | 5 | 3 | 10 | 7 | 6 | 一组 Pod 之间通信很频繁，想让它们一起调度到同一个机架上，能做到吗？ |
| q63 | howto | 7 | 43 | 3 | 7 | 7 | 3 | 2 | 5 | 4 | 3 | 3 | 3 | 3 | 3 | 4 | 6 | 4 | 4 | 3 | 4 | 怎么给整个集群的 Pod 安全标准设一个默认级别，同时豁免某些命名空间？ |
| q64 | paraphrase | – | 3 | 4 | 1 | 14 | 1 | 1 | 3 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 集群里既有 Linux 机器也有 Windows 机器，怎么保证 Windows 程序不会被分到 Linux 机器上？ |
| q66 | identifier | 1 | – | 2 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | PVC 的 dataSource 字段怎么用来克隆一个已有的卷？ |
| q68 | term | 2 | – | 1 | 22 | 1 | 2 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | Windows 节点上的 Secret 数据是怎么存放的，有什么安全隐患？ |
| q71 | paraphrase | 1 | – | 53 | 12 | 1 | 2 | 2 | 1 | 4 | 4 | 4 | 2 | 4 | 4 | 3 | 4 | 3 | 3 | 3 | 2 | 应用的配置是放进 ConfigMap 好，还是干脆自己定义一种新的资源类型？ |
| q72 | term | 4 | – | 1 | 2 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 安全的 sysctl 和非安全的 sysctl 有什么区别？ |
| q78 | identifier | 2 | 3 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 怎么用 GMSACredentialSpec 给 Windows Pod 配置组管理的服务账号（GMSA）？ |
| q79 | troubleshoot | 11 | 12 | 1 | 2 | 3 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | Pod 里的程序读到的主机名不是完整域名（FQDN），怎么让它返回 FQDN？ |
| q81 | term | – | – | 14 | 3 | 1 | 51 | 11 | 2 | 10 | 13 | 12 | 13 | 12 | 13 | 9 | 7 | 9 | 6 | 9 | 7 | Kubernetes 里有哪几种代理，kubectl proxy 和 kube-proxy 有什么不同？ |
| q85 | identifier | – | – | 1 | 2 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 怎么用 telepresence 把集群里服务的流量转到本机，在本地调试？ |
| q87 | troubleshoot | – | 186 | 37 | 9 | 13 | 53 | 15 | 7 | 25 | 20 | 18 | 20 | 16 | 20 | 10 | 4 | 10 | 8 | 13 | 10 | Pod 里的程序调用 Kubernetes API 被拒绝了，要怎么给它配一个有权限的身份？ |
| q88 | paraphrase | 1 | – | 1 | 1 | 1 | 4 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 新建的 PVC 能不能一创建出来就带着现成的数据，而不是一块空盘？ |
| q89 | term | 1 | – | 1 | 2 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 节点上可以开启交换内存（swap）吗，开了有什么风险？ |
| q90 | howto | – | 45 | 2 | 14 | 11 | 25 | 10 | 9 | 4 | 4 | 6 | 4 | 6 | 4 | 2 | 5 | 2 | 7 | 5 | 5 | 节点上装了 Kubernetes 不认识的特殊硬件，怎么把它作为资源发布出来，让 Pod 可以申请？ |
| q91 | identifier | 8 | 2 | 1 | 1 | 2 | 4 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 用 kubectl scale 扩缩 StatefulSet 时，Pod 按什么顺序创建和删除？ |
| q93 | paraphrase | 18 | – | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | Secret 存在 etcd 里是不是明文，能不能用云厂商的密钥服务来加密？ |
| q97 | paraphrase | – | – | 37 | 3 | 11 | 28 | 6 | 10 | 18 | 9 | 7 | 9 | 6 | 9 | 13 | 9 | 13 | 10 | 15 | 15 | 控制器跑了多个副本，怎么保证同一时刻只有一个副本在真正干活？ |
| q98 | howto | 7 | 3 | 1 | 1 | 1 | 3 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 怎么让一个 Job 的多个 Pod 从同一个任务队列里取活，并行处理？ |
