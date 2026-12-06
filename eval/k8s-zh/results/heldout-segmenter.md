# Evaluation: heldout half

- date: 2026-12-06
- labels: `eval/k8s-zh/questions.md`, digest `b4cad2cf01d023e5`; 19 questions in this half
- split: `eval/k8s-zh/split.json`, seed 20261206
- index: `data/k8s-zh.db`, 1697 files
- weights: `config/strategy_weights.json`, digest `68304e49e44b5c6d`; configured unit_share 0.5, segmenter jieba; compared: jieba, bigram

Held-out half: these are the numbers to report. Nothing is to be chosen from them.

NDCG@10 is the objective; MRR, Hit@1, Hit@10 and P@10 are tripwires. ties@1 counts questions whose first place was shared and then broken by path. W/T/L compares each system's NDCG@10 question by question with the configured weights at unit_share 0.5 and segmenter jieba: on a few dozen questions, a gap in the means that rests on two or three questions is not a finding.

| system | unit_share | segmenter | NDCG@10 | MRR | Hit@1 | Hit@10 | P@10 | ties@1 | W/T/L |
|---|---|---|---|---|---|---|---|---|---|
| file_name | – | jieba | 0.145 | 0.206 | 0.158 | 0.263 | 0.042 | 8/19 | 2/1/16 |
| file_name | – | bigram | 0.145 | 0.206 | 0.158 | 0.263 | 0.042 | 8/19 | 2/1/16 |
| file_path | – | jieba | 0.017 | 0.059 | 0.053 | 0.053 | 0.005 | 5/19 | 0/1/18 |
| file_path | – | bigram | 0.017 | 0.059 | 0.053 | 0.053 | 0.005 | 5/19 | 0/1/18 |
| section | 0.5 | jieba | 0.502 | 0.582 | 0.474 | 0.789 | 0.174 | 2/19 | 5/3/11 |
| section | 0.5 | bigram | 0.472 | 0.556 | 0.421 | 0.789 | 0.153 | 2/19 | 5/2/12 |
| fts | 0.5 | jieba | 0.411 | 0.490 | 0.368 | 0.789 | 0.163 | 8/19 | 4/1/14 |
| fts | 0.5 | bigram | 0.491 | 0.599 | 0.474 | 0.842 | 0.179 | 6/19 | 6/2/11 |
| rrf | 0.5 | jieba | 0.492 | 0.496 | 0.263 | 0.842 | 0.205 | 0/19 | 4/3/12 |
| rrf | 0.5 | bigram | 0.588 | 0.669 | 0.526 | 0.895 | 0.205 | 1/19 | 5/4/10 |
| weights | 0.5 | jieba | 0.614 | 0.640 | 0.474 | 0.947 | 0.237 | 1/19 | – |
| weights | 0.5 | bigram | 0.620 | 0.673 | 0.526 | 1.000 | 0.221 | 2/19 | 6/8/5 |

## Segmenters compared (unit_share 0.5)

W/T/L here compares each system under another segmenter with the same system under jieba.

| system | NDCG@10 jieba | NDCG@10 bigram | bigram vs jieba (W/T/L) |
|---|---|---|---|
| file_name | 0.145 | 0.145 | 0/19/0 |
| file_path | 0.017 | 0.017 | 0/19/0 |
| section | 0.502 | 0.472 | 6/10/3 |
| fts | 0.411 | 0.491 | 10/7/2 |
| rrf | 0.492 | 0.588 | 9/7/3 |
| weights | 0.614 | 0.620 | 6/8/5 |

## NDCG@10 by question type (unit_share 0.5)

| system | howto (7) | identifier (2) | paraphrase (4) | term (4) | troubleshoot (2) |
|---|---|---|---|---|---|
| file_name (jieba) | 0.141 | 0.160 | 0.000 | 0.361 | 0.000 |
| file_name (bigram) | 0.141 | 0.160 | 0.000 | 0.361 | 0.000 |
| file_path (jieba) | 0.000 | 0.160 | 0.000 | 0.000 | 0.000 |
| file_path (bigram) | 0.000 | 0.160 | 0.000 | 0.000 | 0.000 |
| section (jieba) | 0.516 | 0.420 | 0.157 | 0.769 | 0.689 |
| section (bigram) | 0.535 | 0.319 | 0.232 | 0.543 | 0.746 |
| fts (jieba) | 0.309 | 0.824 | 0.458 | 0.320 | 0.449 |
| fts (bigram) | 0.460 | 0.755 | 0.528 | 0.349 | 0.549 |
| rrf (jieba) | 0.458 | 0.602 | 0.259 | 0.771 | 0.408 |
| rrf (bigram) | 0.536 | 0.720 | 0.457 | 0.727 | 0.621 |
| weights (jieba) | 0.545 | 0.741 | 0.420 | 0.741 | 0.866 |
| weights (bigram) | 0.562 | 0.702 | 0.543 | 0.637 | 0.861 |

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
