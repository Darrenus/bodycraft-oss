# Evaluation: tuning half

- date: 2026-12-06
- labels: `eval/k8s-zh/questions.md`, digest `b4cad2cf01d023e5`; 20 questions in this half
- split: `eval/k8s-zh/split.json`, seed 20261206
- index: `data/k8s-zh.db`, 1697 files
- weights: `config/strategy_weights.json`, digest `68304e49e44b5c6d`; configured unit_share 0.5, segmenter jieba; compared: jieba, bigram

NDCG@10 is the objective; MRR, Hit@1, Hit@10 and P@10 are tripwires. ties@1 counts questions whose first place was shared and then broken by path. W/T/L compares each system's NDCG@10 question by question with the configured weights at unit_share 0.5 and segmenter jieba: on a few dozen questions, a gap in the means that rests on two or three questions is not a finding.

| system | unit_share | segmenter | NDCG@10 | MRR | Hit@1 | Hit@10 | P@10 | ties@1 | W/T/L |
|---|---|---|---|---|---|---|---|---|---|
| file_name | – | jieba | 0.169 | 0.289 | 0.250 | 0.300 | 0.060 | 12/20 | 1/2/17 |
| file_name | – | bigram | 0.169 | 0.289 | 0.250 | 0.300 | 0.060 | 12/20 | 1/2/17 |
| file_path | – | jieba | 0.059 | 0.122 | 0.100 | 0.150 | 0.015 | 9/20 | 0/2/18 |
| file_path | – | bigram | 0.059 | 0.122 | 0.100 | 0.150 | 0.015 | 9/20 | 0/2/18 |
| section | 0.5 | jieba | 0.472 | 0.522 | 0.350 | 0.900 | 0.180 | 3/20 | 4/6/10 |
| section | 0.5 | bigram | 0.513 | 0.591 | 0.450 | 0.950 | 0.190 | 4/20 | 7/4/9 |
| fts | 0.5 | jieba | 0.353 | 0.445 | 0.250 | 0.800 | 0.130 | 5/20 | 2/3/15 |
| fts | 0.5 | bigram | 0.344 | 0.386 | 0.150 | 0.850 | 0.150 | 4/20 | 2/4/14 |
| rrf | 0.5 | jieba | 0.440 | 0.503 | 0.300 | 0.800 | 0.175 | 0/20 | 5/4/11 |
| rrf | 0.5 | bigram | 0.455 | 0.513 | 0.300 | 0.850 | 0.190 | 0/20 | 6/3/11 |
| weights | 0.5 | jieba | 0.585 | 0.668 | 0.550 | 0.900 | 0.225 | 1/20 | – |
| weights | 0.5 | bigram | 0.556 | 0.667 | 0.550 | 0.900 | 0.210 | 1/20 | 3/8/9 |

## Segmenters compared (unit_share 0.5)

W/T/L here compares each system under another segmenter with the same system under jieba.

| system | NDCG@10 jieba | NDCG@10 bigram | bigram vs jieba (W/T/L) |
|---|---|---|---|
| file_name | 0.169 | 0.169 | 0/20/0 |
| file_path | 0.059 | 0.059 | 0/20/0 |
| section | 0.472 | 0.513 | 8/8/4 |
| fts | 0.353 | 0.344 | 5/7/8 |
| rrf | 0.440 | 0.455 | 7/10/3 |
| weights | 0.585 | 0.556 | 3/8/9 |

## NDCG@10 by question type (unit_share 0.5)

| system | howto (7) | identifier (2) | paraphrase (4) | term (5) | troubleshoot (2) |
|---|---|---|---|---|---|
| file_name (jieba) | 0.034 | 0.380 | 0.000 | 0.414 | 0.160 |
| file_name (bigram) | 0.034 | 0.380 | 0.000 | 0.414 | 0.160 |
| file_path (jieba) | 0.000 | 0.509 | 0.000 | 0.000 | 0.080 |
| file_path (bigram) | 0.000 | 0.509 | 0.000 | 0.000 | 0.080 |
| section (jieba) | 0.550 | 0.569 | 0.234 | 0.506 | 0.490 |
| section (bigram) | 0.665 | 0.538 | 0.255 | 0.508 | 0.487 |
| fts (jieba) | 0.524 | 0.420 | 0.101 | 0.307 | 0.304 |
| fts (bigram) | 0.562 | 0.332 | 0.066 | 0.278 | 0.319 |
| rrf (jieba) | 0.397 | 0.432 | 0.129 | 0.735 | 0.485 |
| rrf (bigram) | 0.467 | 0.467 | 0.086 | 0.717 | 0.489 |
| weights (jieba) | 0.676 | 0.821 | 0.139 | 0.713 | 0.601 |
| weights (bigram) | 0.719 | 0.543 | 0.083 | 0.693 | 0.605 |

## Best unit_share on this half

Highest mean NDCG@10; a tie goes to the configured value.

- section (jieba): 0.5
- section (bigram): 0.5
- fts (jieba): 0.5
- fts (bigram): 0.5
- rrf (jieba): 0.5
- rrf (bigram): 0.5
- weights (jieba): 0.5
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
| q28 | paraphrase | – | – | – | – | 5 | 10 | 183 | 122 | 64 | 48 | 96 | 15 | 只允许前端连后端数据库，别的 Pod 一律不让连，怎么做？ |
| q29 | troubleshoot | 1 | 1 | 3 | 3 | 1 | 1 | 6 | 4 | 1 | 1 | 1 | 1 | 集群里的 DNS 解析不了 Service 的名字，怎么排查？ |
| q30 | term | 12 | 12 | – | – | 1 | 1 | 6 | 6 | 2 | 2 | 2 | 2 | RBAC 里 Role 和 ClusterRole 有什么区别？ |
| q33 | howto | 142 | 142 | 155 | 155 | 2 | 1 | 10 | 2 | 7 | 3 | 3 | 1 | 用 kubeadm 搭建高可用的控制平面，要怎么做？ |
| q35 | howto | 17 | 17 | – | – | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 怎么备份和恢复 etcd 的数据？ |
| q39 | identifier | – | – | 1 | 1 | 3 | 8 | 2 | 3 | 3 | 3 | 1 | 2 | 用 kubectl logs 查看上一次崩溃的容器的日志 |
| q40 | term | 1 | 1 | 14 | 14 | 1 | 1 | 1 | 2 | 1 | 1 | 1 | 1 | Pod 的 QoS 类有哪几种，是怎么划分的？ |
