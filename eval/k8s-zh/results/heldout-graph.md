# Evaluation: heldout half

- date: 2026-12-09
- labels: `eval/k8s-zh/questions.md`, digest `32160490d331d99a`; 49 questions in this half
- split: `eval/k8s-zh/split-2.json`, seed 20261207; extends `split.json` (digest `b4cad2cf01d023e5`)
- index: `data/k8s-zh.db`, 1697 files
- weights: `config/strategy_weights.json`, digest `68304e49e44b5c6d`; configured unit_share 0.5, segmenter jieba
- graph: 162 linked entities, 1387 links, glossary `reference/glossary`, digest `2bbe8956d5fe0bc4`

Held-out half: these are the numbers to report. Nothing is to be chosen from them.

NDCG@10 is the objective; MRR, Hit@1, Hit@10 and P@10 are tripwires. ties@1 counts questions whose first place was shared and then broken by path. W/T/L compares each system's NDCG@10 question by question with the configured weights at unit_share 0.5: on a few dozen questions, a gap in the means that rests on two or three questions is not a finding. p is a two-sided sign test on the wins and losses, ties left out; with many rows, some small p values are expected by chance.

| system | unit_share | NDCG@10 | MRR | Hit@1 | Hit@10 | P@10 | ties@1 | W/T/L | p |
|---|---|---|---|---|---|---|---|---|---|
| file_name | – | 0.159 | 0.229 | 0.163 | 0.367 | 0.057 | 28/49 | 3/5/41 | < 0.001 |
| file_path | – | 0.029 | 0.058 | 0.020 | 0.102 | 0.012 | 23/49 | 0/5/44 | < 0.001 |
| section | 0.5 | 0.498 | 0.590 | 0.469 | 0.796 | 0.163 | 4/49 | 10/10/29 | 0.003 |
| section | 1 | 0.519 | 0.625 | 0.551 | 0.776 | 0.167 | 17/49 | 8/12/29 | < 0.001 |
| fts | 0.5 | 0.449 | 0.545 | 0.388 | 0.837 | 0.169 | 10/49 | 11/6/32 | 0.002 |
| fts | 1 | 0.480 | 0.589 | 0.449 | 0.857 | 0.180 | 17/49 | 12/5/32 | 0.004 |
| graph | – | 0.188 | 0.343 | 0.306 | 0.429 | 0.065 | 6/49 | 5/5/39 | < 0.001 |
| rrf | 0.5 | 0.492 | 0.542 | 0.388 | 0.816 | 0.188 | 0/49 | 7/12/30 | < 0.001 |
| rrf | 1 | 0.502 | 0.573 | 0.429 | 0.796 | 0.186 | 0/49 | 7/12/30 | < 0.001 |
| weights | 0.5 | 0.606 | 0.688 | 0.571 | 0.898 | 0.212 | 1/49 | – | – |
| weights | 1 | 0.609 | 0.683 | 0.571 | 0.918 | 0.216 | 3/49 | 15/23/11 | 0.56 |
| weights+graph | 0.5 | 0.594 | 0.702 | 0.612 | 0.857 | 0.206 | 0/49 | 11/24/14 | 0.69 |
| weights+graph | 1 | 0.600 | 0.712 | 0.633 | 0.857 | 0.202 | 0/49 | 13/16/20 | 0.30 |

## Rank fusion over chosen paths

Each row fuses only the paths it names (segmenter jieba); W/T/L and p compare it with the configured weights, as above.

| paths | unit_share | NDCG@10 | MRR | Hit@1 | Hit@10 | P@10 | W/T/L | p |
|---|---|---|---|---|---|---|---|---|
| section+fts | 0.5 | 0.548 | 0.617 | 0.490 | 0.878 | 0.196 | 11/11/27 | 0.01 |
| section+fts | 1 | 0.585 | 0.681 | 0.571 | 0.878 | 0.200 | 17/10/22 | 0.52 |
| section+fts+graph | 0.5 | 0.456 | 0.574 | 0.429 | 0.857 | 0.180 | 11/6/32 | 0.002 |
| section+fts+graph | 1 | 0.468 | 0.601 | 0.490 | 0.837 | 0.178 | 12/6/31 | 0.005 |

## Pairs compared

Each row compares two systems named before the run (segmenter jieba): W/T/L counts the questions on which the first scored a higher, equal or lower NDCG@10 than the second.

| first | second | NDCG@10 first | NDCG@10 second | W/T/L | p |
|---|---|---|---|---|---|
| weights+graph u=0.5 | weights u=0.5 | 0.594 | 0.606 | 11/24/14 | 0.69 |
| rrf:section+fts+graph u=1 | rrf:section+fts u=1 | 0.468 | 0.585 | 11/11/27 | 0.01 |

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
| weights+graph | file_name | path | 0.594 | 0.581 | -0.013 | 9/28/12 | 0.66 | q02, q07, q12, q34, q36, q43, q60, q61, q63, q68, q79, q88 | q19, q26, q48, q66, q71, q72, q81, q91, q93 |
| weights+graph | file_path | path | 0.594 | 0.598 | +0.004 | 2/46/1 | 1.00 | q05 | q02, q81 |
| weights+graph | section | path | 0.594 | 0.491 | -0.103 | 11/9/29 | 0.006 | q02, q05, q07, q12, q13, q17, q18, q21, q25, q26, q34, q36, q42, q43, q54, q59, q60, q61, q63, q68, q72, q78, q79, q85, q88, q89, q91, q93, q98 | q06, q14, q19, q31, q37, q46, q48, q66, q71, q81, q97 |
| weights+graph | fts | path | 0.594 | 0.470 | -0.124 | 7/13/29 | < 0.001 | q05, q06, q07, q13, q14, q17, q19, q21, q26, q31, q43, q46, q48, q54, q59, q60, q61, q63, q64, q66, q71, q78, q79, q88, q89, q91, q93, q97, q98 | q02, q12, q25, q34, q36, q37, q42 |
| weights+graph | graph | path | 0.594 | 0.606 | +0.012 | 14/24/11 | 0.69 | q02, q06, q13, q18, q26, q36, q37, q42, q46, q48, q61 | q07, q09, q12, q25, q31, q43, q51, q59, q60, q62, q68, q90, q93, q97 |
| weights+graph | balanced | profile | 0.594 | 0.594 | +0.000 | 0/49/0 | 1.00 | – | – |
| weights+graph | multi | profile | 0.594 | 0.604 | +0.009 | 6/40/3 | 0.51 | q42, q46, q48 | q09, q51, q59, q60, q62, q97 |
| weights+graph | precise | profile | 0.594 | 0.570 | -0.024 | 8/24/17 | 0.11 | q05, q06, q07, q13, q17, q26, q31, q43, q60, q63, q68, q78, q79, q88, q93, q97, q98 | q02, q12, q37, q42, q48, q66, q72, q91 |
| weights+graph | semantic | profile | 0.594 | 0.594 | +0.000 | 0/49/0 | 1.00 | – | – |

## NDCG@10 by question type (unit_share 0.5)

| system | howto (10) | identifier (10) | paraphrase (10) | term (10) | troubleshoot (9) |
|---|---|---|---|---|---|
| file_name | 0.125 | 0.175 | 0.069 | 0.334 | 0.087 |
| file_path | 0.049 | 0.066 | 0.028 | 0.000 | 0.000 |
| section | 0.539 | 0.564 | 0.200 | 0.757 | 0.423 |
| fts | 0.312 | 0.708 | 0.426 | 0.456 | 0.332 |
| graph | 0.169 | 0.233 | 0.064 | 0.381 | 0.084 |
| rrf | 0.404 | 0.611 | 0.294 | 0.733 | 0.413 |
| weights | 0.514 | 0.760 | 0.452 | 0.777 | 0.519 |
| weights+graph | 0.509 | 0.785 | 0.407 | 0.746 | 0.516 |
| weights-file_name | 0.498 | 0.781 | 0.458 | 0.704 | 0.487 |
| weights-file_path | 0.514 | 0.760 | 0.452 | 0.794 | 0.519 |
| weights-section | 0.326 | 0.698 | 0.449 | 0.583 | 0.407 |
| weights-fts | 0.582 | 0.553 | 0.184 | 0.764 | 0.451 |
| weights-balanced | 0.514 | 0.760 | 0.452 | 0.777 | 0.519 |
| weights-multi | 0.514 | 0.760 | 0.452 | 0.777 | 0.519 |
| weights-precise | 0.509 | 0.764 | 0.448 | 0.794 | 0.509 |
| weights-semantic | 0.514 | 0.760 | 0.452 | 0.777 | 0.519 |
| weights+graph-file_name | 0.493 | 0.813 | 0.417 | 0.721 | 0.449 |
| weights+graph-file_path | 0.516 | 0.781 | 0.407 | 0.762 | 0.516 |
| weights+graph-section | 0.347 | 0.708 | 0.412 | 0.636 | 0.338 |
| weights+graph-fts | 0.465 | 0.624 | 0.152 | 0.783 | 0.308 |
| weights+graph-graph | 0.514 | 0.760 | 0.452 | 0.777 | 0.519 |
| weights+graph-balanced | 0.509 | 0.785 | 0.407 | 0.746 | 0.516 |
| weights+graph-multi | 0.528 | 0.776 | 0.424 | 0.755 | 0.527 |
| weights+graph-precise | 0.469 | 0.803 | 0.377 | 0.771 | 0.417 |
| weights+graph-semantic | 0.509 | 0.785 | 0.407 | 0.746 | 0.516 |

## Per question (unit_share 0.5)

Rank of the first relevant page; – means no relevant page was retrieved at all.

| id | type | file_name | file_path | section | fts | graph | rrf | weights | weights+graph | question |
|---|---|---|---|---|---|---|---|---|---|---|
| q02 | howto | 2 | 24 | 4 | 8 | 6 | 4 | 5 | 3 | 怎么让 Pod 只运行在指定的几台节点上？ |
| q05 | identifier | 3 | 1 | 1 | 1 | 67 | 2 | 1 | 1 | kubectl drain 怎么安全地清空一个节点？ |
| q06 | paraphrase | – | – | 70 | 5 | 54 | 11 | 8 | 7 | 节点维护的时候，怎样保证应用至少还有几个副本在运行？ |
| q07 | troubleshoot | 15 | 13 | 2 | 2 | 92 | 2 | 1 | 1 | Pod 一直处于 Pending 状态，怎么排查？ |
| q09 | howto | – | – | 3 | 23 | – | 7 | 9 | 13 | 怎么进入正在运行的容器里执行命令？ |
| q12 | term | 1 | – | 1 | 10 | 1 | 1 | 1 | 1 | Ingress 和 Ingress 控制器有什么区别？ |
| q13 | howto | – | – | 1 | 1 | 1 | 1 | 1 | 1 | 如何配置存活探针和就绪探针？ |
| q14 | paraphrase | – | – | 6 | 1 | – | 2 | 2 | 2 | 应用启动很慢，健康检查总在它准备好之前就把它重启了，怎么办？ |
| q17 | howto | – | – | 1 | 2 | – | 2 | 1 | 1 | 如何从私有镜像仓库拉取镜像？ |
| q18 | howto | 1 | – | 1 | 3 | 1 | 1 | 1 | 1 | Deployment 更新出问题了，怎么回滚到上一个版本？ |
| q19 | identifier | – | – | – | 1 | – | 2 | 2 | 2 | maxSurge 和 maxUnavailable 分别是什么意思？ |
| q21 | paraphrase | – | – | 1 | 1 | – | 2 | 1 | 1 | 想让一个任务每天凌晨自动跑一次，怎么配置？ |
| q25 | term | – | – | 1 | 1 | 1 | 1 | 1 | 1 | 持久卷有哪几种访问模式？ |
| q26 | howto | – | – | 2 | 13 | 1 | 5 | 2 | 1 | 如何修改集群默认的 StorageClass？ |
| q31 | howto | – | – | 93 | 5 | – | 17 | 7 | 9 | 怎么让容器以非 root 用户运行？ |
| q34 | troubleshoot | 145 | 162 | 1 | 8 | – | 7 | 1 | 1 | kubeadm 集群的证书过期了，怎么续期？ |
| q36 | term | 1 | – | 1 | 19 | 1 | 1 | 2 | 1 | Init 容器有什么用？ |
| q37 | term | – | – | 4 | 1 | 1 | 2 | 2 | 3 | 边车容器和普通容器有什么不同？ |
| q38 | paraphrase | – | – | 32 | 16 | 34 | 28 | 13 | 25 | 节点磁盘快满了，上面的 Pod 被赶走了，这是什么机制？ |
| q42 | identifier | – | – | 4 | 2 | 1 | 5 | 3 | 3 | 怎么用 CertificateSigningRequest 给新用户签发访问集群的客户端证书？ |
| q43 | troubleshoot | 136 | 147 | 4 | 6 | – | 5 | 5 | 9 | kubeadm init 执行到一半失败了，想把这台机器恢复干净再重来，怎么做？ |
| q45 | troubleshoot | – | – | – | 103 | – | 338 | 149 | 150 | 持久卷底层的存储出了故障，Kubernetes 能发现并报告出来吗？ |
| q46 | troubleshoot | – | – | 31 | 10 | 1 | 59 | 14 | 1 | 有台节点突然宕机了，上面运行的 Pod 会被自动转移到别的节点吗？ |
| q48 | identifier | 14 | 59 | 1 | 1 | 1 | 1 | 1 | 1 | 怎么用 LimitRange 给命名空间里的容器设置 CPU 的 min 和 max？ |
| q51 | troubleshoot | 1 | – | 1 | 2 | 1 | 1 | 1 | 1 | 改了 ConfigMap 里的 Redis 配置，可 Redis 用的还是旧配置，怎么回事？ |
| q52 | identifier | – | 15 | 2 | 1 | 1 | 4 | 1 | 1 | kubectl get pods -l 的标签选择算符怎么写，比如选出 environment 为 production 或 qa 的 Pod？ |
| q54 | term | – | – | 1 | 1 | – | 1 | 1 | 1 | 什么是卷的绑定挂载选项，有什么用？ |
| q59 | term | – | – | 1 | 1 | 12 | 1 | 1 | 1 | 调度器性能调优里说的节点打分阈值是什么意思？ |
| q60 | troubleshoot | 12 | – | 2 | 1 | – | 1 | 1 | 1 | 集群里的 DNS 查询延迟很高，还时不时超时，有什么办法改善？ |
| q61 | identifier | 5 | – | 2 | 2 | 1 | 1 | 1 | 1 | kube-proxy 的 iptables 模式和 IPVS 模式有什么区别？ |
| q62 | paraphrase | 6 | – | 10 | 2 | – | 6 | 2 | 13 | 一组 Pod 之间通信很频繁，想让它们一起调度到同一个机架上，能做到吗？ |
| q63 | howto | 7 | 43 | 3 | 7 | – | 3 | 2 | 2 | 怎么给整个集群的 Pod 安全标准设一个默认级别，同时豁免某些命名空间？ |
| q64 | paraphrase | – | 3 | 4 | 1 | – | 1 | 1 | 1 | 集群里既有 Linux 机器也有 Windows 机器，怎么保证 Windows 程序不会被分到 Linux 机器上？ |
| q66 | identifier | 1 | – | 2 | 1 | – | 1 | 1 | 1 | PVC 的 dataSource 字段怎么用来克隆一个已有的卷？ |
| q68 | term | 2 | – | 1 | 22 | – | 2 | 1 | 2 | Windows 节点上的 Secret 数据是怎么存放的，有什么安全隐患？ |
| q71 | paraphrase | 1 | – | 53 | 12 | 3 | 2 | 2 | 2 | 应用的配置是放进 ConfigMap 好，还是干脆自己定义一种新的资源类型？ |
| q72 | term | 4 | – | 1 | 2 | 1 | 1 | 1 | 1 | 安全的 sysctl 和非安全的 sysctl 有什么区别？ |
| q78 | identifier | 2 | 3 | 1 | 1 | – | 1 | 1 | 1 | 怎么用 GMSACredentialSpec 给 Windows Pod 配置组管理的服务账号（GMSA）？ |
| q79 | troubleshoot | 11 | 12 | 1 | 2 | – | 1 | 1 | 1 | Pod 里的程序读到的主机名不是完整域名（FQDN），怎么让它返回 FQDN？ |
| q81 | term | – | – | 14 | 3 | – | 51 | 11 | 11 | Kubernetes 里有哪几种代理，kubectl proxy 和 kube-proxy 有什么不同？ |
| q85 | identifier | – | – | 1 | 2 | – | 1 | 1 | 1 | 怎么用 telepresence 把集群里服务的流量转到本机，在本地调试？ |
| q87 | troubleshoot | – | 186 | 37 | 9 | 42 | 53 | 15 | 17 | Pod 里的程序调用 Kubernetes API 被拒绝了，要怎么给它配一个有权限的身份？ |
| q88 | paraphrase | 1 | – | 1 | 1 | – | 4 | 1 | 1 | 新建的 PVC 能不能一创建出来就带着现成的数据，而不是一块空盘？ |
| q89 | term | 1 | – | 1 | 2 | 7 | 1 | 1 | 1 | 节点上可以开启交换内存（swap）吗，开了有什么风险？ |
| q90 | howto | – | 45 | 2 | 14 | 71 | 25 | 10 | 16 | 节点上装了 Kubernetes 不认识的特殊硬件，怎么把它作为资源发布出来，让 Pod 可以申请？ |
| q91 | identifier | 8 | 2 | 1 | 1 | 3 | 4 | 1 | 1 | 用 kubectl scale 扩缩 StatefulSet 时，Pod 按什么顺序创建和删除？ |
| q93 | paraphrase | 18 | – | 1 | 1 | 2 | 1 | 1 | 1 | Secret 存在 etcd 里是不是明文，能不能用云厂商的密钥服务来加密？ |
| q97 | paraphrase | – | – | 37 | 3 | 7 | 28 | 6 | 9 | 控制器跑了多个副本，怎么保证同一时刻只有一个副本在真正干活？ |
| q98 | howto | 7 | 3 | 1 | 1 | 1 | 3 | 1 | 1 | 怎么让一个 Job 的多个 Pod 从同一个任务队列里取活，并行处理？ |
