# Evaluation: tuning half

- date: 2026-12-06
- labels: `eval/k8s-zh/questions.md`, digest `b4cad2cf01d023e5`; 20 questions in this half
- split: `eval/k8s-zh/split.json`, seed 20261206
- index: `data/k8s-zh.db`, 1697 files
- weights: `config/strategy_weights.json`, digest `7060ff9830225f12`; configured unit_share 0.5

NDCG@10 is the objective; MRR, Hit@1, Hit@10 and P@10 are tripwires. ties@1 counts questions whose first place was shared and then broken by path. W/T/L compares each system's NDCG@10 question by question with the configured weights at unit_share 0.5: on a few dozen questions, a gap in the means that rests on two or three questions is not a finding.

| system | unit_share | NDCG@10 | MRR | Hit@1 | Hit@10 | P@10 | ties@1 | W/T/L |
|---|---|---|---|---|---|---|---|---|
| file_name | – | 0.169 | 0.289 | 0.250 | 0.300 | 0.060 | 12/20 | 1/3/16 |
| file_path | – | 0.059 | 0.122 | 0.100 | 0.150 | 0.015 | 9/20 | 1/2/17 |
| section | 0 | 0.465 | 0.558 | 0.400 | 0.950 | 0.170 | 6/20 | 4/5/11 |
| section | 0.25 | 0.498 | 0.595 | 0.450 | 0.950 | 0.180 | 4/20 | 7/5/8 |
| section | 0.5 | 0.513 | 0.591 | 0.450 | 0.950 | 0.190 | 4/20 | 8/4/8 |
| section | 0.75 | 0.493 | 0.560 | 0.400 | 0.900 | 0.185 | 5/20 | 7/4/9 |
| section | 1 | 0.464 | 0.555 | 0.400 | 0.850 | 0.175 | 10/20 | 6/5/9 |
| fts | 0 | 0.258 | 0.329 | 0.150 | 0.700 | 0.110 | 10/20 | 1/3/16 |
| fts | 0.25 | 0.319 | 0.356 | 0.150 | 0.800 | 0.145 | 3/20 | 1/4/15 |
| fts | 0.5 | 0.344 | 0.386 | 0.150 | 0.850 | 0.150 | 4/20 | 1/4/15 |
| fts | 0.75 | 0.358 | 0.409 | 0.200 | 0.800 | 0.150 | 6/20 | 2/4/14 |
| fts | 1 | 0.346 | 0.386 | 0.200 | 0.800 | 0.140 | 10/20 | 3/3/14 |
| rrf | 0 | 0.469 | 0.567 | 0.400 | 0.850 | 0.190 | 0/20 | 8/4/8 |
| rrf | 0.25 | 0.451 | 0.519 | 0.300 | 0.850 | 0.185 | 0/20 | 7/3/10 |
| rrf | 0.5 | 0.455 | 0.513 | 0.300 | 0.850 | 0.190 | 0/20 | 7/3/10 |
| rrf | 0.75 | 0.450 | 0.530 | 0.350 | 0.800 | 0.185 | 0/20 | 7/3/10 |
| rrf | 1 | 0.444 | 0.525 | 0.350 | 0.800 | 0.180 | 0/20 | 7/3/10 |
| weights | 0 | 0.521 | 0.604 | 0.450 | 0.900 | 0.205 | 1/20 | 2/8/10 |
| weights | 0.25 | 0.544 | 0.637 | 0.500 | 0.900 | 0.210 | 1/20 | 3/13/4 |
| weights | 0.5 | 0.556 | 0.667 | 0.550 | 0.900 | 0.210 | 1/20 | – |
| weights | 0.75 | 0.552 | 0.661 | 0.550 | 0.800 | 0.200 | 1/20 | 5/9/6 |
| weights | 1 | 0.529 | 0.639 | 0.550 | 0.800 | 0.200 | 4/20 | 6/6/8 |

## NDCG@10 by question type (unit_share 0.5)

| system | howto (7) | identifier (2) | paraphrase (4) | term (5) | troubleshoot (2) |
|---|---|---|---|---|---|
| file_name | 0.034 | 0.380 | 0.000 | 0.414 | 0.160 |
| file_path | 0.000 | 0.509 | 0.000 | 0.000 | 0.080 |
| section | 0.665 | 0.538 | 0.255 | 0.508 | 0.487 |
| fts | 0.562 | 0.332 | 0.066 | 0.278 | 0.319 |
| rrf | 0.467 | 0.467 | 0.086 | 0.717 | 0.489 |
| weights | 0.719 | 0.543 | 0.083 | 0.693 | 0.605 |

## Best unit_share on this half

Highest mean NDCG@10; a tie goes to the configured value.

- section: 0.5
- fts: 0.75
- rrf: 0
- weights: 0.5

## Per question (unit_share 0.5)

Rank of the first relevant page; – means no relevant page was retrieved at all.

| id | type | file_name | file_path | section | fts | rrf | weights | question |
|---|---|---|---|---|---|---|---|---|
| q01 | term | – | – | 1 | 3 | 1 | 1 | 污点和容忍度是什么？ |
| q03 | paraphrase | – | – | 2 | 10 | 5 | 6 | 容器老是因为内存不够被系统杀掉，该怎么处理？ |
| q04 | howto | 12 | – | 2 | 6 | 2 | 3 | 如何给命名空间设置 CPU 和内存的总配额？ |
| q08 | troubleshoot | – | – | 2 | 2 | 3 | 1 | 容器反复重启，状态显示 CrashLoopBackOff，怎么查原因？ |
| q10 | identifier | 1 | 1 | 1 | 3 | 2 | 1 | 用 kubectl port-forward 访问集群里的应用 |
| q11 | paraphrase | – | – | 4 | 3 | 8 | 7 | 怎么让集群外面的用户访问到我部署的应用？ |
| q15 | term | 1 | – | 9 | 2 | 2 | 2 | ConfigMap 和 Secret 有什么区别？ |
| q16 | howto | 111 | 36 | 3 | 64 | 3 | 9 | 怎么把配置文件以文件的形式挂载进 Pod？ |
| q20 | term | 1 | – | 7 | 3 | 1 | 1 | 什么时候该用 StatefulSet 而不是 Deployment？ |
| q22 | howto | 2 | – | 1 | 1 | 2 | 1 | Job 执行完之后，怎么让它自动被清理掉？ |
| q23 | howto | 24 | – | 4 | 1 | 1 | 1 | 如何根据 CPU 使用率自动扩缩 Pod 的副本数？ |
| q24 | paraphrase | – | – | 125 | 97 | 118 | 94 | 访问量突然变大的时候，能不能让服务的实例数自己涨上去？ |
| q27 | howto | – | – | 1 | 3 | 14 | 1 | 怎么用网络策略限制 Pod 之间的访问？ |
| q28 | paraphrase | – | – | 10 | 126 | 49 | 15 | 只允许前端连后端数据库，别的 Pod 一律不让连，怎么做？ |
| q29 | troubleshoot | 1 | 3 | 1 | 4 | 1 | 1 | 集群里的 DNS 解析不了 Service 的名字，怎么排查？ |
| q30 | term | 12 | – | 1 | 6 | 2 | 2 | RBAC 里 Role 和 ClusterRole 有什么区别？ |
| q33 | howto | 142 | 155 | 1 | 2 | 3 | 1 | 用 kubeadm 搭建高可用的控制平面，要怎么做？ |
| q35 | howto | 17 | – | 1 | 1 | 1 | 1 | 怎么备份和恢复 etcd 的数据？ |
| q39 | identifier | – | 1 | 8 | 3 | 3 | 2 | 用 kubectl logs 查看上一次崩溃的容器的日志 |
| q40 | term | 1 | 14 | 1 | 2 | 1 | 1 | Pod 的 QoS 类有哪几种，是怎么划分的？ |
