# Evaluation: heldout half

- date: 2026-12-08
- labels: `eval/k8s-zh/questions.md`, digest `32160490d331d99a`; 49 questions in this half
- split: `eval/k8s-zh/split-2.json`, seed 20261207; extends `split.json` (digest `b4cad2cf01d023e5`)
- index: `data/k8s-zh.db`, 1697 files
- weights: `config/strategy_weights.json`, digest `68304e49e44b5c6d`; configured unit_share 0.5, segmenter jieba
- vectors: `BAAI/bge-small-zh-v1.5@7999e1d3359715c523056ef9478215996d62a620`, 17574 chunks, top 100 files per question; question form instruction

Held-out half: these are the numbers to report. Nothing is to be chosen from them.

NDCG@10 is the objective; MRR, Hit@1, Hit@10 and P@10 are tripwires. ties@1 counts questions whose first place was shared and then broken by path. W/T/L compares each system's NDCG@10 question by question with the configured weights at unit_share 0.5: on a few dozen questions, a gap in the means that rests on two or three questions is not a finding. p is a two-sided sign test on the wins and losses, ties left out; with many rows, some small p values are expected by chance.

| system | unit_share | NDCG@10 | MRR | Hit@1 | Hit@10 | P@10 | ties@1 | W/T/L | p |
|---|---|---|---|---|---|---|---|---|---|
| file_name | – | 0.159 | 0.229 | 0.163 | 0.367 | 0.057 | 28/49 | 3/5/41 | < 0.001 |
| file_path | – | 0.029 | 0.058 | 0.020 | 0.102 | 0.012 | 23/49 | 0/5/44 | < 0.001 |
| section | 0.5 | 0.498 | 0.590 | 0.469 | 0.796 | 0.163 | 4/49 | 10/10/29 | 0.003 |
| fts | 0.5 | 0.449 | 0.545 | 0.388 | 0.837 | 0.169 | 10/49 | 11/6/32 | 0.002 |
| vector | – | 0.569 | 0.666 | 0.571 | 0.816 | 0.188 | 0/49 | 20/5/24 | 0.65 |
| rrf | 0.5 | 0.492 | 0.542 | 0.388 | 0.816 | 0.188 | 0/49 | 7/12/30 | < 0.001 |
| weights | 0.5 | 0.606 | 0.688 | 0.571 | 0.898 | 0.212 | 1/49 | – | – |
| weights+vector | 0.5 | 0.657 | 0.746 | 0.673 | 0.918 | 0.220 | 0/49 | 26/7/16 | 0.16 |

## Ablation (unit_share 0.5)

Each row switches one component off and keeps everything else. A path is switched off by taking out its rates, so a file that only it found leaves the candidates; the other weights are not rescaled. A profile is dropped from the max-merge. W/T/L counts the questions on which the system without the component scored a higher, equal or lower NDCG@10 than the system it was taken from: its losses are the questions the component helped, listed under "worse without".

| system | switched off | kind | NDCG@10 with | NDCG@10 without | change | W/T/L | p | worse without | better without |
|---|---|---|---|---|---|---|---|---|---|
| weights | file_name | path | 0.606 | 0.588 | -0.019 | 11/24/14 | 0.69 | q02, q07, q12, q34, q36, q43, q51, q60, q61, q62, q63, q68, q88, q93 | q19, q26, q38, q46, q48, q66, q71, q72, q81, q91, q98 |
| weights | file_path | path | 0.606 | 0.610 | +0.003 | 1/48/0 | 1.00 | – | q81 |
| weights | section | path | 0.606 | 0.494 | -0.112 | 12/6/31 | 0.005 | q02, q05, q09, q12, q13, q17, q18, q21, q25, q26, q34, q36, q37, q42, q48, q51, q54, q60, q61, q62, q63, q68, q72, q78, q79, q85, q88, q89, q90, q91, q93 | q06, q07, q14, q19, q31, q43, q59, q66, q71, q81, q87, q97 |
| weights | fts | path | 0.606 | 0.508 | -0.098 | 9/11/29 | 0.002 | q05, q06, q07, q12, q14, q17, q19, q21, q26, q31, q37, q42, q43, q48, q51, q52, q54, q59, q60, q61, q62, q64, q66, q71, q79, q88, q91, q93, q97 | q02, q09, q13, q25, q34, q36, q63, q90, q98 |
| weights | balanced | profile | 0.606 | 0.606 | +0.000 | 0/49/0 | 1.00 | – | – |
| weights | multi | profile | 0.606 | 0.606 | +0.000 | 0/49/0 | 1.00 | – | – |
| weights | precise | profile | 0.606 | 0.607 | +0.001 | 4/40/5 | 1.00 | q12, q60, q62, q63, q88 | q48, q66, q72, q81 |
| weights | semantic | profile | 0.606 | 0.606 | +0.000 | 0/49/0 | 1.00 | – | – |
| weights+vector | file_name | path | 0.657 | 0.651 | -0.005 | 3/40/6 | 0.51 | q02, q36, q43, q51, q61, q71 | q19, q81, q98 |
| weights+vector | file_path | path | 0.657 | 0.657 | -0.000 | 0/48/1 | 1.00 | q02 | – |
| weights+vector | section | path | 0.657 | 0.639 | -0.018 | 7/24/18 | 0.04 | q12, q13, q14, q17, q21, q25, q34, q36, q51, q54, q61, q63, q64, q79, q87, q88, q90, q97 | q09, q19, q37, q43, q46, q66, q71 |
| weights+vector | fts | path | 0.657 | 0.626 | -0.031 | 6/17/26 | < 0.001 | q02, q07, q12, q14, q19, q21, q38, q46, q48, q51, q52, q59, q60, q61, q63, q64, q66, q71, q79, q81, q87, q88, q90, q91, q93, q97 | q09, q25, q34, q42, q43, q98 |
| weights+vector | vector | path | 0.657 | 0.606 | -0.050 | 16/7/26 | 0.16 | q02, q09, q13, q14, q25, q26, q36, q37, q38, q42, q43, q46, q48, q51, q60, q61, q66, q71, q72, q78, q81, q87, q88, q90, q97, q98 | q05, q06, q07, q17, q19, q21, q31, q34, q52, q54, q59, q62, q63, q64, q91, q93 |
| weights+vector | balanced | profile | 0.657 | 0.657 | +0.000 | 0/49/0 | 1.00 | – | – |
| weights+vector | multi | profile | 0.657 | 0.657 | +0.000 | 0/49/0 | 1.00 | – | – |
| weights+vector | precise | profile | 0.657 | 0.657 | +0.000 | 1/48/0 | 1.00 | – | q02 |
| weights+vector | semantic | profile | 0.657 | 0.672 | +0.015 | 23/10/16 | 0.34 | q02, q09, q12, q13, q25, q26, q34, q37, q38, q42, q51, q66, q71, q78, q81, q87 | q05, q06, q07, q14, q17, q19, q21, q31, q36, q43, q46, q52, q54, q59, q61, q62, q63, q64, q88, q90, q91, q93, q97 |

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
| weights-file_name | 0.498 | 0.781 | 0.458 | 0.704 | 0.487 |
| weights-file_path | 0.514 | 0.760 | 0.452 | 0.794 | 0.519 |
| weights-section | 0.326 | 0.698 | 0.449 | 0.583 | 0.407 |
| weights-fts | 0.582 | 0.553 | 0.184 | 0.764 | 0.451 |
| weights-balanced | 0.514 | 0.760 | 0.452 | 0.777 | 0.519 |
| weights-multi | 0.514 | 0.760 | 0.452 | 0.777 | 0.519 |
| weights-precise | 0.509 | 0.764 | 0.448 | 0.794 | 0.509 |
| weights-semantic | 0.514 | 0.760 | 0.452 | 0.777 | 0.519 |
| weights+vector-file_name | 0.640 | 0.771 | 0.416 | 0.875 | 0.545 |
| weights+vector-file_path | 0.653 | 0.760 | 0.417 | 0.877 | 0.568 |
| weights+vector-section | 0.624 | 0.788 | 0.393 | 0.857 | 0.522 |
| weights+vector-fts | 0.637 | 0.721 | 0.351 | 0.871 | 0.541 |
| weights+vector-vector | 0.514 | 0.760 | 0.452 | 0.777 | 0.519 |
| weights+vector-balanced | 0.653 | 0.760 | 0.417 | 0.877 | 0.568 |
| weights+vector-multi | 0.653 | 0.760 | 0.417 | 0.877 | 0.568 |
| weights+vector-precise | 0.654 | 0.760 | 0.417 | 0.877 | 0.568 |
| weights+vector-semantic | 0.611 | 0.810 | 0.491 | 0.850 | 0.587 |

## Per question (unit_share 0.5)

Rank of the first relevant page; – means no relevant page was retrieved at all.

| id | type | file_name | file_path | section | fts | vector | rrf | weights | weights+vector | question |
|---|---|---|---|---|---|---|---|---|---|---|
| q02 | howto | 2 | 24 | 4 | 8 | 1 | 4 | 5 | 1 | 怎么让 Pod 只运行在指定的几台节点上？ |
| q05 | identifier | 3 | 1 | 1 | 1 | 1 | 2 | 1 | 1 | kubectl drain 怎么安全地清空一个节点？ |
| q06 | paraphrase | – | – | 70 | 5 | 17 | 11 | 8 | 11 | 节点维护的时候，怎样保证应用至少还有几个副本在运行？ |
| q07 | troubleshoot | 15 | 13 | 2 | 2 | 2 | 2 | 1 | 1 | Pod 一直处于 Pending 状态，怎么排查？ |
| q09 | howto | – | – | 3 | 23 | 1 | 7 | 9 | 1 | 怎么进入正在运行的容器里执行命令？ |
| q12 | term | 1 | – | 1 | 10 | 1 | 1 | 1 | 1 | Ingress 和 Ingress 控制器有什么区别？ |
| q13 | howto | – | – | 1 | 1 | 1 | 1 | 1 | 1 | 如何配置存活探针和就绪探针？ |
| q14 | paraphrase | – | – | 6 | 1 | 1 | 2 | 2 | 1 | 应用启动很慢，健康检查总在它准备好之前就把它重启了，怎么办？ |
| q17 | howto | – | – | 1 | 2 | 1 | 2 | 1 | 1 | 如何从私有镜像仓库拉取镜像？ |
| q18 | howto | 1 | – | 1 | 3 | 1 | 1 | 1 | 1 | Deployment 更新出问题了，怎么回滚到上一个版本？ |
| q19 | identifier | – | – | – | 1 | 2 | 2 | 2 | 2 | maxSurge 和 maxUnavailable 分别是什么意思？ |
| q21 | paraphrase | – | – | 1 | 1 | 17 | 2 | 1 | 8 | 想让一个任务每天凌晨自动跑一次，怎么配置？ |
| q25 | term | – | – | 1 | 1 | 1 | 1 | 1 | 1 | 持久卷有哪几种访问模式？ |
| q26 | howto | – | – | 2 | 13 | 1 | 5 | 2 | 1 | 如何修改集群默认的 StorageClass？ |
| q31 | howto | – | – | 93 | 5 | 29 | 17 | 7 | 19 | 怎么让容器以非 root 用户运行？ |
| q34 | troubleshoot | 145 | 162 | 1 | 8 | 4 | 7 | 1 | 1 | kubeadm 集群的证书过期了，怎么续期？ |
| q36 | term | 1 | – | 1 | 19 | 1 | 1 | 2 | 1 | Init 容器有什么用？ |
| q37 | term | – | – | 4 | 1 | 1 | 2 | 2 | 1 | 边车容器和普通容器有什么不同？ |
| q38 | paraphrase | – | – | 32 | 16 | 5 | 28 | 13 | 4 | 节点磁盘快满了，上面的 Pod 被赶走了，这是什么机制？ |
| q42 | identifier | – | – | 4 | 2 | 1 | 5 | 3 | 1 | 怎么用 CertificateSigningRequest 给新用户签发访问集群的客户端证书？ |
| q43 | troubleshoot | 136 | 147 | 4 | 6 | 5 | 5 | 5 | 4 | kubeadm init 执行到一半失败了，想把这台机器恢复干净再重来，怎么做？ |
| q45 | troubleshoot | – | – | – | 103 | 42 | 338 | 149 | 62 | 持久卷底层的存储出了故障，Kubernetes 能发现并报告出来吗？ |
| q46 | troubleshoot | – | – | 31 | 10 | 3 | 59 | 14 | 3 | 有台节点突然宕机了，上面运行的 Pod 会被自动转移到别的节点吗？ |
| q48 | identifier | 14 | 59 | 1 | 1 | 1 | 1 | 1 | 1 | 怎么用 LimitRange 给命名空间里的容器设置 CPU 的 min 和 max？ |
| q51 | troubleshoot | 1 | – | 1 | 2 | 2 | 1 | 1 | 1 | 改了 ConfigMap 里的 Redis 配置，可 Redis 用的还是旧配置，怎么回事？ |
| q52 | identifier | – | 15 | 2 | 1 | 6 | 4 | 1 | 2 | kubectl get pods -l 的标签选择算符怎么写，比如选出 environment 为 production 或 qa 的 Pod？ |
| q54 | term | – | – | 1 | 1 | 1 | 1 | 1 | 1 | 什么是卷的绑定挂载选项，有什么用？ |
| q59 | term | – | – | 1 | 1 | 2 | 1 | 1 | 1 | 调度器性能调优里说的节点打分阈值是什么意思？ |
| q60 | troubleshoot | 12 | – | 2 | 1 | 1 | 1 | 1 | 1 | 集群里的 DNS 查询延迟很高，还时不时超时，有什么办法改善？ |
| q61 | identifier | 5 | – | 2 | 2 | 1 | 1 | 1 | 1 | kube-proxy 的 iptables 模式和 IPVS 模式有什么区别？ |
| q62 | paraphrase | 6 | – | 10 | 2 | 39 | 6 | 2 | 24 | 一组 Pod 之间通信很频繁，想让它们一起调度到同一个机架上，能做到吗？ |
| q63 | howto | 7 | 43 | 3 | 7 | 7 | 3 | 2 | 5 | 怎么给整个集群的 Pod 安全标准设一个默认级别，同时豁免某些命名空间？ |
| q64 | paraphrase | – | 3 | 4 | 1 | 14 | 1 | 1 | 3 | 集群里既有 Linux 机器也有 Windows 机器，怎么保证 Windows 程序不会被分到 Linux 机器上？ |
| q66 | identifier | 1 | – | 2 | 1 | 1 | 1 | 1 | 1 | PVC 的 dataSource 字段怎么用来克隆一个已有的卷？ |
| q68 | term | 2 | – | 1 | 22 | 1 | 2 | 1 | 1 | Windows 节点上的 Secret 数据是怎么存放的，有什么安全隐患？ |
| q71 | paraphrase | 1 | – | 53 | 12 | 1 | 2 | 2 | 1 | 应用的配置是放进 ConfigMap 好，还是干脆自己定义一种新的资源类型？ |
| q72 | term | 4 | – | 1 | 2 | 1 | 1 | 1 | 1 | 安全的 sysctl 和非安全的 sysctl 有什么区别？ |
| q78 | identifier | 2 | 3 | 1 | 1 | 1 | 1 | 1 | 1 | 怎么用 GMSACredentialSpec 给 Windows Pod 配置组管理的服务账号（GMSA）？ |
| q79 | troubleshoot | 11 | 12 | 1 | 2 | 3 | 1 | 1 | 1 | Pod 里的程序读到的主机名不是完整域名（FQDN），怎么让它返回 FQDN？ |
| q81 | term | – | – | 14 | 3 | 1 | 51 | 11 | 2 | Kubernetes 里有哪几种代理，kubectl proxy 和 kube-proxy 有什么不同？ |
| q85 | identifier | – | – | 1 | 2 | 1 | 1 | 1 | 1 | 怎么用 telepresence 把集群里服务的流量转到本机，在本地调试？ |
| q87 | troubleshoot | – | 186 | 37 | 9 | 13 | 53 | 15 | 7 | Pod 里的程序调用 Kubernetes API 被拒绝了，要怎么给它配一个有权限的身份？ |
| q88 | paraphrase | 1 | – | 1 | 1 | 1 | 4 | 1 | 1 | 新建的 PVC 能不能一创建出来就带着现成的数据，而不是一块空盘？ |
| q89 | term | 1 | – | 1 | 2 | 1 | 1 | 1 | 1 | 节点上可以开启交换内存（swap）吗，开了有什么风险？ |
| q90 | howto | – | 45 | 2 | 14 | 11 | 25 | 10 | 9 | 节点上装了 Kubernetes 不认识的特殊硬件，怎么把它作为资源发布出来，让 Pod 可以申请？ |
| q91 | identifier | 8 | 2 | 1 | 1 | 2 | 4 | 1 | 1 | 用 kubectl scale 扩缩 StatefulSet 时，Pod 按什么顺序创建和删除？ |
| q93 | paraphrase | 18 | – | 1 | 1 | 1 | 1 | 1 | 1 | Secret 存在 etcd 里是不是明文，能不能用云厂商的密钥服务来加密？ |
| q97 | paraphrase | – | – | 37 | 3 | 11 | 28 | 6 | 10 | 控制器跑了多个副本，怎么保证同一时刻只有一个副本在真正干活？ |
| q98 | howto | 7 | 3 | 1 | 1 | 1 | 3 | 1 | 1 | 怎么让一个 Job 的多个 Pod 从同一个任务队列里取活，并行处理？ |
