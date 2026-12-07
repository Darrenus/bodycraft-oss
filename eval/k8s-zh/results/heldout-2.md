# Evaluation: heldout half

- date: 2026-12-07
- labels: `eval/k8s-zh/questions.md`, digest `32160490d331d99a`; 49 questions in this half
- split: `eval/k8s-zh/split-2.json`, seed 20261207; extends `split.json` (digest `b4cad2cf01d023e5`)
- index: `data/k8s-zh.db`, 1697 files
- weights: `config/strategy_weights.json`, digest `68304e49e44b5c6d`; configured unit_share 0.5, segmenter jieba; compared: jieba, bigram

Held-out half: these are the numbers to report. Nothing is to be chosen from them.

NDCG@10 is the objective; MRR, Hit@1, Hit@10 and P@10 are tripwires. ties@1 counts questions whose first place was shared and then broken by path. W/T/L compares each system's NDCG@10 question by question with the configured weights at unit_share 0.5 and segmenter jieba: on a few dozen questions, a gap in the means that rests on two or three questions is not a finding. p is a two-sided sign test on the wins and losses, ties left out; with many rows, some small p values are expected by chance.

| system | unit_share | segmenter | NDCG@10 | MRR | Hit@1 | Hit@10 | P@10 | ties@1 | W/T/L | p |
|---|---|---|---|---|---|---|---|---|---|---|
| file_name | – | jieba | 0.159 | 0.229 | 0.163 | 0.367 | 0.057 | 28/49 | 3/5/41 | < 0.001 |
| file_name | – | bigram | 0.159 | 0.229 | 0.163 | 0.367 | 0.057 | 28/49 | 3/5/41 | < 0.001 |
| file_path | – | jieba | 0.029 | 0.058 | 0.020 | 0.102 | 0.012 | 23/49 | 0/5/44 | < 0.001 |
| file_path | – | bigram | 0.029 | 0.058 | 0.020 | 0.102 | 0.012 | 23/49 | 0/5/44 | < 0.001 |
| section | 0 | jieba | 0.478 | 0.578 | 0.449 | 0.776 | 0.163 | 10/49 | 8/10/31 | < 0.001 |
| section | 0 | bigram | 0.444 | 0.560 | 0.429 | 0.735 | 0.141 | 9/49 | 10/7/32 | < 0.001 |
| section | 0.25 | jieba | 0.495 | 0.588 | 0.469 | 0.816 | 0.165 | 4/49 | 10/9/30 | 0.002 |
| section | 0.25 | bigram | 0.467 | 0.575 | 0.449 | 0.776 | 0.147 | 6/49 | 10/7/32 | < 0.001 |
| section | 0.5 | jieba | 0.498 | 0.590 | 0.469 | 0.796 | 0.163 | 4/49 | 10/10/29 | 0.003 |
| section | 0.5 | bigram | 0.476 | 0.601 | 0.490 | 0.776 | 0.145 | 6/49 | 10/7/32 | < 0.001 |
| section | 0.75 | jieba | 0.507 | 0.614 | 0.510 | 0.776 | 0.163 | 3/49 | 10/11/28 | 0.005 |
| section | 0.75 | bigram | 0.472 | 0.592 | 0.490 | 0.776 | 0.143 | 8/49 | 8/8/33 | < 0.001 |
| section | 1 | jieba | 0.519 | 0.625 | 0.551 | 0.776 | 0.167 | 17/49 | 8/12/29 | < 0.001 |
| section | 1 | bigram | 0.474 | 0.593 | 0.510 | 0.776 | 0.141 | 19/49 | 9/9/31 | < 0.001 |
| fts | 0 | jieba | 0.368 | 0.465 | 0.306 | 0.796 | 0.141 | 26/49 | 8/4/37 | < 0.001 |
| fts | 0 | bigram | 0.407 | 0.505 | 0.327 | 0.837 | 0.145 | 14/49 | 7/7/35 | < 0.001 |
| fts | 0.25 | jieba | 0.432 | 0.533 | 0.388 | 0.816 | 0.161 | 9/49 | 9/6/34 | < 0.001 |
| fts | 0.25 | bigram | 0.444 | 0.533 | 0.388 | 0.816 | 0.161 | 7/49 | 11/7/31 | 0.003 |
| fts | 0.5 | jieba | 0.449 | 0.545 | 0.388 | 0.837 | 0.169 | 10/49 | 11/6/32 | 0.002 |
| fts | 0.5 | bigram | 0.478 | 0.567 | 0.429 | 0.837 | 0.171 | 7/49 | 14/6/29 | 0.03 |
| fts | 0.75 | jieba | 0.469 | 0.552 | 0.388 | 0.837 | 0.182 | 10/49 | 12/5/32 | 0.004 |
| fts | 0.75 | bigram | 0.494 | 0.597 | 0.469 | 0.816 | 0.171 | 6/49 | 15/4/30 | 0.04 |
| fts | 1 | jieba | 0.479 | 0.588 | 0.449 | 0.837 | 0.178 | 17/49 | 11/6/32 | 0.002 |
| fts | 1 | bigram | 0.496 | 0.604 | 0.490 | 0.837 | 0.180 | 18/49 | 16/4/29 | 0.07 |
| rrf | 0 | jieba | 0.481 | 0.538 | 0.388 | 0.796 | 0.180 | 0/49 | 6/10/33 | < 0.001 |
| rrf | 0 | bigram | 0.508 | 0.617 | 0.490 | 0.816 | 0.176 | 1/49 | 8/10/31 | < 0.001 |
| rrf | 0.25 | jieba | 0.490 | 0.542 | 0.388 | 0.816 | 0.188 | 0/49 | 7/13/29 | < 0.001 |
| rrf | 0.25 | bigram | 0.517 | 0.613 | 0.490 | 0.837 | 0.182 | 2/49 | 8/11/30 | < 0.001 |
| rrf | 0.5 | jieba | 0.492 | 0.542 | 0.388 | 0.816 | 0.188 | 0/49 | 7/12/30 | < 0.001 |
| rrf | 0.5 | bigram | 0.522 | 0.606 | 0.469 | 0.837 | 0.184 | 1/49 | 7/13/29 | < 0.001 |
| rrf | 0.75 | jieba | 0.501 | 0.558 | 0.408 | 0.816 | 0.192 | 1/49 | 8/12/29 | < 0.001 |
| rrf | 0.75 | bigram | 0.528 | 0.608 | 0.490 | 0.857 | 0.184 | 1/49 | 7/14/28 | < 0.001 |
| rrf | 1 | jieba | 0.502 | 0.572 | 0.429 | 0.796 | 0.186 | 0/49 | 7/12/30 | < 0.001 |
| rrf | 1 | bigram | 0.523 | 0.600 | 0.490 | 0.837 | 0.180 | 0/49 | 9/12/28 | 0.003 |
| weights | 0 | jieba | 0.558 | 0.660 | 0.551 | 0.837 | 0.196 | 2/49 | 9/16/24 | 0.01 |
| weights | 0 | bigram | 0.552 | 0.653 | 0.551 | 0.878 | 0.190 | 3/49 | 12/12/25 | 0.05 |
| weights | 0.25 | jieba | 0.584 | 0.685 | 0.571 | 0.878 | 0.204 | 0/49 | 7/26/16 | 0.09 |
| weights | 0.25 | bigram | 0.569 | 0.660 | 0.551 | 0.918 | 0.194 | 1/49 | 10/18/21 | 0.07 |
| weights | 0.5 | jieba | 0.606 | 0.688 | 0.571 | 0.898 | 0.212 | 1/49 | – | – |
| weights | 0.5 | bigram | 0.590 | 0.681 | 0.571 | 0.918 | 0.200 | 2/49 | 12/21/16 | 0.57 |
| weights | 0.75 | jieba | 0.620 | 0.701 | 0.592 | 0.939 | 0.220 | 1/49 | 15/28/6 | 0.08 |
| weights | 0.75 | bigram | 0.597 | 0.700 | 0.592 | 0.918 | 0.200 | 2/49 | 15/17/17 | 0.86 |
| weights | 1 | jieba | 0.609 | 0.683 | 0.571 | 0.918 | 0.216 | 3/49 | 15/23/11 | 0.56 |
| weights | 1 | bigram | 0.592 | 0.688 | 0.571 | 0.898 | 0.198 | 3/49 | 18/12/19 | 1.00 |

## Segmenters compared (unit_share 0.5)

W/T/L here compares each system under another segmenter with the same system under jieba.

| system | NDCG@10 jieba | NDCG@10 bigram | bigram vs jieba (W/T/L) | p |
|---|---|---|---|---|
| file_name | 0.159 | 0.159 | 0/49/0 | 1.00 |
| file_path | 0.029 | 0.029 | 0/49/0 | 1.00 |
| section | 0.498 | 0.476 | 10/25/14 | 0.54 |
| fts | 0.449 | 0.478 | 18/19/12 | 0.36 |
| rrf | 0.492 | 0.522 | 17/22/10 | 0.25 |
| weights | 0.606 | 0.590 | 12/21/16 | 0.57 |

## NDCG@10 by question type (unit_share 0.5)

| system | howto (10) | identifier (10) | paraphrase (10) | term (10) | troubleshoot (9) |
|---|---|---|---|---|---|
| file_name (jieba) | 0.125 | 0.175 | 0.069 | 0.334 | 0.087 |
| file_name (bigram) | 0.125 | 0.175 | 0.069 | 0.334 | 0.087 |
| file_path (jieba) | 0.049 | 0.066 | 0.028 | 0.000 | 0.000 |
| file_path (bigram) | 0.049 | 0.066 | 0.028 | 0.000 | 0.000 |
| section (jieba) | 0.539 | 0.564 | 0.200 | 0.757 | 0.423 |
| section (bigram) | 0.542 | 0.510 | 0.217 | 0.713 | 0.389 |
| fts (jieba) | 0.312 | 0.708 | 0.426 | 0.456 | 0.332 |
| fts (bigram) | 0.429 | 0.724 | 0.406 | 0.488 | 0.330 |
| rrf (jieba) | 0.404 | 0.611 | 0.294 | 0.733 | 0.413 |
| rrf (bigram) | 0.468 | 0.632 | 0.363 | 0.713 | 0.425 |
| weights (jieba) | 0.514 | 0.760 | 0.452 | 0.777 | 0.519 |
| weights (bigram) | 0.549 | 0.729 | 0.442 | 0.727 | 0.493 |

## Per question (unit_share 0.5)

Rank of the first relevant page; – means no relevant page was retrieved at all.

| id | type | file_name (jieba) | file_name (bigram) | file_path (jieba) | file_path (bigram) | section (jieba) | section (bigram) | fts (jieba) | fts (bigram) | rrf (jieba) | rrf (bigram) | weights (jieba) | weights (bigram) | question |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| q02 | howto | 2 | 2 | 24 | 24 | 4 | 3 | 8 | 1 | 4 | 3 | 5 | 4 | 怎么让 Pod 只运行在指定的几台节点上？ |
| q05 | identifier | 3 | 3 | 1 | 1 | 1 | 1 | 1 | 1 | 2 | 1 | 1 | 1 | kubectl drain 怎么安全地清空一个节点？ |
| q06 | paraphrase | – | – | – | – | 70 | 67 | 5 | 3 | 11 | 9 | 8 | 5 | 节点维护的时候，怎样保证应用至少还有几个副本在运行？ |
| q07 | troubleshoot | 15 | 15 | 13 | 13 | 2 | 2 | 2 | 2 | 2 | 2 | 1 | 1 | Pod 一直处于 Pending 状态，怎么排查？ |
| q09 | howto | – | – | – | – | 3 | 2 | 23 | 10 | 7 | 3 | 9 | 5 | 怎么进入正在运行的容器里执行命令？ |
| q12 | term | 1 | 1 | – | – | 1 | 1 | 10 | 10 | 1 | 1 | 1 | 1 | Ingress 和 Ingress 控制器有什么区别？ |
| q13 | howto | – | – | – | – | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 如何配置存活探针和就绪探针？ |
| q14 | paraphrase | – | – | – | – | 6 | 5 | 1 | 1 | 2 | 1 | 2 | 1 | 应用启动很慢，健康检查总在它准备好之前就把它重启了，怎么办？ |
| q17 | howto | – | – | – | – | 1 | 1 | 2 | 1 | 2 | 1 | 1 | 1 | 如何从私有镜像仓库拉取镜像？ |
| q18 | howto | 1 | 1 | – | – | 1 | 1 | 3 | 2 | 1 | 1 | 1 | 1 | Deployment 更新出问题了，怎么回滚到上一个版本？ |
| q19 | identifier | – | – | – | – | – | – | 1 | 1 | 2 | 2 | 2 | 2 | maxSurge 和 maxUnavailable 分别是什么意思？ |
| q21 | paraphrase | – | – | – | – | 1 | 1 | 1 | 1 | 2 | 1 | 1 | 1 | 想让一个任务每天凌晨自动跑一次，怎么配置？ |
| q25 | term | – | – | – | – | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 持久卷有哪几种访问模式？ |
| q26 | howto | – | – | – | – | 2 | 2 | 13 | 12 | 5 | 3 | 2 | 2 | 如何修改集群默认的 StorageClass？ |
| q31 | howto | – | – | – | – | 93 | 92 | 5 | 6 | 17 | 23 | 7 | 7 | 怎么让容器以非 root 用户运行？ |
| q34 | troubleshoot | 145 | 145 | 162 | 162 | 1 | 1 | 8 | 2 | 7 | 1 | 1 | 1 | kubeadm 集群的证书过期了，怎么续期？ |
| q36 | term | 1 | 1 | – | – | 1 | 5 | 19 | 45 | 1 | 1 | 2 | 3 | Init 容器有什么用？ |
| q37 | term | – | – | – | – | 4 | 4 | 1 | 1 | 2 | 2 | 2 | 2 | 边车容器和普通容器有什么不同？ |
| q38 | paraphrase | – | – | – | – | 32 | 22 | 16 | 12 | 28 | 19 | 13 | 6 | 节点磁盘快满了，上面的 Pod 被赶走了，这是什么机制？ |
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
