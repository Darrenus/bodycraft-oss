# Evaluation: heldout half

- date: 2026-12-06
- labels: `eval/k8s-zh/questions.md`, digest `b4cad2cf01d023e5`; 19 questions in this half
- split: `eval/k8s-zh/split.json`, seed 20261206
- index: `data/k8s-zh.db`, 1697 files
- weights: `config/strategy_weights.json`, digest `7060ff9830225f12`; configured unit_share 0.5

Held-out half: these are the numbers to report. Nothing is to be chosen from them.

NDCG@10 is the objective; MRR, Hit@1, Hit@10 and P@10 are tripwires. ties@1 counts questions whose first place was shared and then broken by path. W/T/L compares each system's NDCG@10 question by question with the configured weights at unit_share 0.5: on a few dozen questions, a gap in the means that rests on two or three questions is not a finding.

| system | unit_share | NDCG@10 | MRR | Hit@1 | Hit@10 | P@10 | ties@1 | W/T/L |
|---|---|---|---|---|---|---|---|---|
| file_name | – | 0.145 | 0.206 | 0.158 | 0.263 | 0.042 | 8/19 | 3/0/16 |
| file_path | – | 0.017 | 0.059 | 0.053 | 0.053 | 0.005 | 5/19 | 0/0/19 |
| section | 0 | 0.426 | 0.499 | 0.368 | 0.737 | 0.147 | 4/19 | 5/1/13 |
| section | 0.25 | 0.461 | 0.516 | 0.368 | 0.789 | 0.158 | 2/19 | 5/2/12 |
| section | 0.5 | 0.472 | 0.556 | 0.421 | 0.789 | 0.153 | 2/19 | 5/2/12 |
| section | 0.75 | 0.472 | 0.558 | 0.421 | 0.789 | 0.153 | 4/19 | 3/3/13 |
| section | 1 | 0.477 | 0.577 | 0.474 | 0.789 | 0.153 | 7/19 | 3/3/13 |
| fts | 0 | 0.385 | 0.485 | 0.263 | 0.789 | 0.137 | 8/19 | 2/0/17 |
| fts | 0.25 | 0.458 | 0.542 | 0.368 | 0.789 | 0.168 | 5/19 | 4/1/14 |
| fts | 0.5 | 0.484 | 0.573 | 0.421 | 0.842 | 0.179 | 6/19 | 4/1/14 |
| fts | 0.75 | 0.486 | 0.596 | 0.474 | 0.842 | 0.179 | 4/19 | 4/0/15 |
| fts | 1 | 0.469 | 0.562 | 0.421 | 0.895 | 0.189 | 10/19 | 6/0/13 |
| rrf | 0 | 0.534 | 0.598 | 0.421 | 0.842 | 0.200 | 1/19 | 5/1/13 |
| rrf | 0.25 | 0.583 | 0.662 | 0.526 | 0.895 | 0.205 | 1/19 | 7/3/9 |
| rrf | 0.5 | 0.588 | 0.669 | 0.526 | 0.895 | 0.205 | 1/19 | 7/4/8 |
| rrf | 0.75 | 0.594 | 0.684 | 0.579 | 0.895 | 0.205 | 1/19 | 7/4/8 |
| rrf | 1 | 0.577 | 0.633 | 0.526 | 0.895 | 0.205 | 0/19 | 8/2/9 |
| weights | 0 | 0.557 | 0.610 | 0.474 | 0.947 | 0.211 | 3/19 | 1/4/14 |
| weights | 0.25 | 0.587 | 0.634 | 0.526 | 1.000 | 0.216 | 1/19 | 2/8/9 |
| weights | 0.5 | 0.620 | 0.673 | 0.526 | 1.000 | 0.221 | 2/19 | – |
| weights | 0.75 | 0.633 | 0.717 | 0.579 | 1.000 | 0.221 | 2/19 | 4/11/4 |
| weights | 1 | 0.640 | 0.726 | 0.579 | 1.000 | 0.232 | 3/19 | 7/6/6 |

## NDCG@10 by question type (unit_share 0.5)

| system | howto (7) | identifier (2) | paraphrase (4) | term (4) | troubleshoot (2) |
|---|---|---|---|---|---|
| file_name | 0.141 | 0.160 | 0.000 | 0.361 | 0.000 |
| file_path | 0.000 | 0.160 | 0.000 | 0.000 | 0.000 |
| section | 0.535 | 0.319 | 0.232 | 0.543 | 0.746 |
| fts | 0.439 | 0.755 | 0.528 | 0.349 | 0.549 |
| rrf | 0.536 | 0.720 | 0.457 | 0.727 | 0.621 |
| weights | 0.562 | 0.702 | 0.543 | 0.637 | 0.861 |

## Per question (unit_share 0.5)

Rank of the first relevant page; – means no relevant page was retrieved at all.

| id | type | file_name | file_path | section | fts | rrf | weights | question |
|---|---|---|---|---|---|---|---|---|
| q02 | howto | 2 | 24 | 3 | 2 | 3 | 4 | 怎么让 Pod 只运行在指定的几台节点上？ |
| q05 | identifier | 3 | 1 | 1 | 1 | 1 | 1 | kubectl drain 怎么安全地清空一个节点？ |
| q06 | paraphrase | – | – | 67 | 3 | 9 | 5 | 节点维护的时候，怎样保证应用至少还有几个副本在运行？ |
| q07 | troubleshoot | 15 | 13 | 2 | 2 | 2 | 1 | Pod 一直处于 Pending 状态，怎么排查？ |
| q09 | howto | – | – | 2 | 10 | 3 | 5 | 怎么进入正在运行的容器里执行命令？ |
| q12 | term | 1 | – | 1 | 10 | 1 | 1 | Ingress 和 Ingress 控制器有什么区别？ |
| q13 | howto | – | – | 1 | 1 | 1 | 1 | 如何配置存活探针和就绪探针？ |
| q14 | paraphrase | – | – | 5 | 1 | 1 | 1 | 应用启动很慢，健康检查总在它准备好之前就把它重启了，怎么办？ |
| q17 | howto | – | – | 1 | 1 | 1 | 1 | 如何从私有镜像仓库拉取镜像？ |
| q18 | howto | 1 | – | 1 | 2 | 1 | 1 | Deployment 更新出问题了，怎么回滚到上一个版本？ |
| q19 | identifier | – | – | – | 1 | 2 | 2 | maxSurge 和 maxUnavailable 分别是什么意思？ |
| q21 | paraphrase | – | – | 1 | 1 | 1 | 1 | 想让一个任务每天凌晨自动跑一次，怎么配置？ |
| q25 | term | – | – | 1 | 1 | 1 | 1 | 持久卷有哪几种访问模式？ |
| q26 | howto | – | – | 2 | 12 | 3 | 2 | 如何修改集群默认的 StorageClass？ |
| q31 | howto | – | – | 92 | 6 | 23 | 7 | 怎么让容器以非 root 用户运行？ |
| q34 | troubleshoot | 145 | 162 | 1 | 2 | 1 | 1 | kubeadm 集群的证书过期了，怎么续期？ |
| q36 | term | 1 | – | 5 | 45 | 1 | 3 | Init 容器有什么用？ |
| q37 | term | – | – | 4 | 1 | 2 | 2 | 边车容器和普通容器有什么不同？ |
| q38 | paraphrase | – | – | 22 | 12 | 19 | 6 | 节点磁盘快满了，上面的 Pod 被赶走了，这是什么机制？ |
