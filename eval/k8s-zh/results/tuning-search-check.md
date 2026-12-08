# Evaluation: tuning half

- date: 2026-12-08
- labels: `eval/k8s-zh/questions.md`, digest `32160490d331d99a`; 50 questions in this half
- split: `eval/k8s-zh/split-2.json`, seed 20261207; extends `split.json` (digest `b4cad2cf01d023e5`)
- index: `data/k8s-zh.db`, 1697 files
- weights: `config/strategy_weights.json`, digest `68304e49e44b5c6d`; configured unit_share 0.5, segmenter jieba
- vectors: `BAAI/bge-small-zh-v1.5@7999e1d3359715c523056ef9478215996d62a620`, 17574 chunks, top 100 files per question; question form instruction
- other weights: `searched-vector` = `eval/k8s-zh/search/vector-best.json` (digest `5c0a44186660a9d8`, unit_share 0.75, vector on); `searched-literal` = `eval/k8s-zh/search/literal-best.json` (digest `1751384d5beadea2`, unit_share 0.75, vector off); `vector-seed1` = `eval/k8s-zh/search/vector-seed1.json` (digest `eab16c3e2c53d442`, unit_share 1, vector on); `vector-seed2` = `eval/k8s-zh/search/vector-seed2.json` (digest `5c0a44186660a9d8`, unit_share 0.75, vector on); `vector-seed3` = `eval/k8s-zh/search/vector-seed3.json` (digest `4cb98790cf5c896f`, unit_share 0.75, vector on); `vector-seed4` = `eval/k8s-zh/search/vector-seed4.json` (digest `c36ae4cc9dae0997`, unit_share 0.5, vector on); `vector-seed5` = `eval/k8s-zh/search/vector-seed5.json` (digest `79845d8a92007b6b`, unit_share 0.5, vector on); `literal-seed1` = `eval/k8s-zh/search/literal-seed1.json` (digest `84a936b020dc2803`, unit_share 0.75, vector off); `literal-seed2` = `eval/k8s-zh/search/literal-seed2.json` (digest `1751384d5beadea2`, unit_share 0.75, vector off); `literal-seed3` = `eval/k8s-zh/search/literal-seed3.json` (digest `1a40f875fcfe3335`, unit_share 0.75, vector off); `literal-seed4` = `eval/k8s-zh/search/literal-seed4.json` (digest `45dd53ffd90c01af`, unit_share 0.75, vector off); `literal-seed5` = `eval/k8s-zh/search/literal-seed5.json` (digest `305083d64ff02a9b`, unit_share 0.75, vector off)

NDCG@10 is the objective; MRR, Hit@1, Hit@10 and P@10 are tripwires. ties@1 counts questions whose first place was shared and then broken by path. W/T/L compares each system's NDCG@10 question by question with the configured weights at unit_share 0.5: on a few dozen questions, a gap in the means that rests on two or three questions is not a finding. p is a two-sided sign test on the wins and losses, ties left out; with many rows, some small p values are expected by chance.

| system | unit_share | NDCG@10 | MRR | Hit@1 | Hit@10 | P@10 | ties@1 | W/T/L | p |
|---|---|---|---|---|---|---|---|---|---|
| file_name | – | 0.202 | 0.321 | 0.280 | 0.400 | 0.060 | 29/50 | 2/7/41 | < 0.001 |
| file_path | – | 0.072 | 0.126 | 0.080 | 0.180 | 0.026 | 26/50 | 1/4/45 | < 0.001 |
| section | 0.5 | 0.528 | 0.640 | 0.520 | 0.860 | 0.164 | 9/50 | 12/12/26 | 0.03 |
| section | 0.75 | 0.523 | 0.636 | 0.520 | 0.900 | 0.164 | 9/50 | 12/10/28 | 0.02 |
| section | 1 | 0.514 | 0.628 | 0.500 | 0.880 | 0.162 | 20/50 | 11/9/30 | 0.004 |
| fts | 0.5 | 0.422 | 0.504 | 0.340 | 0.760 | 0.150 | 7/50 | 5/9/36 | < 0.001 |
| fts | 0.75 | 0.438 | 0.518 | 0.360 | 0.800 | 0.160 | 8/50 | 7/9/34 | < 0.001 |
| fts | 1 | 0.435 | 0.517 | 0.360 | 0.800 | 0.156 | 14/50 | 9/9/32 | < 0.001 |
| vector | – | 0.582 | 0.713 | 0.600 | 0.900 | 0.198 | 0/50 | 21/8/21 | 1.00 |
| rrf | 0.5 | 0.483 | 0.598 | 0.460 | 0.820 | 0.162 | 0/50 | 10/11/29 | 0.003 |
| rrf | 0.75 | 0.503 | 0.622 | 0.500 | 0.840 | 0.170 | 0/50 | 13/8/29 | 0.02 |
| rrf | 1 | 0.510 | 0.632 | 0.520 | 0.860 | 0.174 | 0/50 | 13/10/27 | 0.04 |
| weights | 0.5 | 0.622 | 0.694 | 0.600 | 0.900 | 0.218 | 1/50 | – | – |
| weights | 0.75 | 0.638 | 0.719 | 0.620 | 0.920 | 0.222 | 1/50 | 15/25/10 | 0.42 |
| weights | 1 | 0.636 | 0.709 | 0.600 | 0.920 | 0.228 | 2/50 | 14/20/16 | 0.86 |
| weights+vector | 0.5 | 0.632 | 0.766 | 0.660 | 0.920 | 0.212 | 0/50 | 21/10/19 | 0.87 |
| weights+vector | 0.75 | 0.634 | 0.766 | 0.660 | 0.920 | 0.214 | 0/50 | 21/10/19 | 0.87 |
| weights+vector | 1 | 0.630 | 0.757 | 0.640 | 0.920 | 0.216 | 0/50 | 21/9/20 | 1.00 |
| weights:literal-seed1 | – | 0.665 | 0.755 | 0.680 | 0.940 | 0.226 | 1/50 | 21/16/13 | 0.23 |
| weights:literal-seed2 | – | 0.668 | 0.760 | 0.700 | 0.940 | 0.228 | 1/50 | 21/16/13 | 0.23 |
| weights:literal-seed3 | – | 0.668 | 0.760 | 0.700 | 0.940 | 0.224 | 1/50 | 21/16/13 | 0.23 |
| weights:literal-seed4 | – | 0.664 | 0.739 | 0.660 | 0.940 | 0.230 | 1/50 | 23/16/11 | 0.06 |
| weights:literal-seed5 | – | 0.667 | 0.761 | 0.700 | 0.940 | 0.222 | 1/50 | 20/16/14 | 0.39 |
| weights:searched-literal | – | 0.668 | 0.760 | 0.700 | 0.940 | 0.228 | 1/50 | 21/16/13 | 0.23 |
| weights:searched-vector | – | 0.724 | 0.857 | 0.800 | 0.960 | 0.234 | 0/50 | 26/13/11 | 0.02 |
| weights:vector-seed1 | – | 0.722 | 0.862 | 0.800 | 0.940 | 0.234 | 0/50 | 26/12/12 | 0.03 |
| weights:vector-seed2 | – | 0.724 | 0.857 | 0.800 | 0.960 | 0.234 | 0/50 | 26/13/11 | 0.02 |
| weights:vector-seed3 | – | 0.718 | 0.875 | 0.820 | 0.940 | 0.232 | 0/50 | 27/11/12 | 0.02 |
| weights:vector-seed4 | – | 0.720 | 0.871 | 0.820 | 0.940 | 0.230 | 0/50 | 27/10/13 | 0.04 |
| weights:vector-seed5 | – | 0.719 | 0.856 | 0.780 | 0.940 | 0.230 | 0/50 | 28/13/9 | 0.003 |

## Rank fusion over chosen paths

Each row fuses only the paths it names (segmenter jieba); W/T/L and p compare it with the configured weights, as above.

| paths | unit_share | NDCG@10 | MRR | Hit@1 | Hit@10 | P@10 | W/T/L | p |
|---|---|---|---|---|---|---|---|---|
| section+fts | 0.5 | 0.532 | 0.653 | 0.500 | 0.820 | 0.180 | 14/10/26 | 0.08 |
| section+fts | 0.75 | 0.567 | 0.679 | 0.540 | 0.900 | 0.192 | 17/12/21 | 0.63 |
| section+fts | 1 | 0.588 | 0.705 | 0.560 | 0.920 | 0.200 | 18/10/22 | 0.64 |
| section+fts+vector | 0.5 | 0.647 | 0.789 | 0.720 | 0.920 | 0.220 | 24/12/14 | 0.14 |
| section+fts+vector | 0.75 | 0.650 | 0.770 | 0.680 | 0.940 | 0.224 | 25/11/14 | 0.11 |
| section+fts+vector | 1 | 0.668 | 0.805 | 0.720 | 0.940 | 0.224 | 27/10/13 | 0.04 |

Best on this half: section+fts+vector at unit_share 1 (highest mean NDCG@10; a tie goes to fewer paths, then the lower unit_share).

## Pairs compared

Each row compares two systems named before the run (segmenter jieba): W/T/L counts the questions on which the first scored a higher, equal or lower NDCG@10 than the second.

| first | second | NDCG@10 first | NDCG@10 second | W/T/L | p |
|---|---|---|---|---|---|
| weights:searched-vector | rrf:section+fts+vector u=1 | 0.724 | 0.668 | 22/14/14 | 0.24 |
| weights:searched-vector | weights u=0.5 | 0.724 | 0.622 | 26/13/11 | 0.02 |
| weights:searched-literal | rrf:section+fts u=1 | 0.668 | 0.588 | 25/11/14 | 0.11 |
| weights:searched-literal | weights u=0.5 | 0.668 | 0.622 | 21/16/13 | 0.23 |

## NDCG@10 by question type (unit_share 0.5)

| system | howto (10) | identifier (10) | paraphrase (10) | term (10) | troubleshoot (10) |
|---|---|---|---|---|---|
| file_name | 0.152 | 0.361 | 0.030 | 0.285 | 0.180 |
| file_path | 0.000 | 0.179 | 0.048 | 0.028 | 0.106 |
| section | 0.600 | 0.631 | 0.266 | 0.663 | 0.480 |
| fts | 0.546 | 0.622 | 0.219 | 0.469 | 0.251 |
| vector | 0.547 | 0.670 | 0.340 | 0.754 | 0.598 |
| rrf | 0.512 | 0.562 | 0.256 | 0.713 | 0.372 |
| weights | 0.729 | 0.777 | 0.275 | 0.771 | 0.556 |
| weights+vector | 0.656 | 0.744 | 0.347 | 0.804 | 0.611 |
| weights:literal-seed1 | 0.729 | 0.818 | 0.346 | 0.780 | 0.652 |
| weights:literal-seed2 | 0.728 | 0.832 | 0.341 | 0.780 | 0.659 |
| weights:literal-seed3 | 0.731 | 0.823 | 0.345 | 0.789 | 0.652 |
| weights:literal-seed4 | 0.733 | 0.836 | 0.342 | 0.756 | 0.654 |
| weights:literal-seed5 | 0.717 | 0.823 | 0.354 | 0.790 | 0.652 |
| weights:searched-literal | 0.728 | 0.832 | 0.341 | 0.780 | 0.659 |
| weights:searched-vector | 0.745 | 0.855 | 0.478 | 0.820 | 0.724 |
| weights:vector-seed1 | 0.733 | 0.859 | 0.489 | 0.840 | 0.686 |
| weights:vector-seed2 | 0.745 | 0.855 | 0.478 | 0.820 | 0.724 |
| weights:vector-seed3 | 0.742 | 0.844 | 0.422 | 0.858 | 0.725 |
| weights:vector-seed4 | 0.754 | 0.849 | 0.439 | 0.843 | 0.714 |
| weights:vector-seed5 | 0.743 | 0.842 | 0.415 | 0.869 | 0.727 |

## Best unit_share on this half

Highest mean NDCG@10; a tie goes to the configured value.

- section: 0.5
- fts: 0.75
- rrf: 1
- weights: 0.75
- weights+vector: 0.75

## Per question (unit_share 0.5)

Rank of the first relevant page; – means no relevant page was retrieved at all.

| id | type | file_name | file_path | section | fts | vector | rrf | weights | weights+vector | weights:literal-seed1 | weights:literal-seed2 | weights:literal-seed3 | weights:literal-seed4 | weights:literal-seed5 | weights:searched-literal | weights:searched-vector | weights:vector-seed1 | weights:vector-seed2 | weights:vector-seed3 | weights:vector-seed4 | weights:vector-seed5 | question |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| q01 | term | – | – | 1 | 3 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 污点和容忍度是什么？ |
| q03 | paraphrase | – | – | 4 | 2 | 1 | 2 | 3 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 容器老是因为内存不够被系统杀掉，该怎么处理？ |
| q04 | howto | 12 | – | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 如何给命名空间设置 CPU 和内存的总配额？ |
| q08 | troubleshoot | – | – | 3 | 1 | 1 | 3 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 容器反复重启，状态显示 CrashLoopBackOff，怎么查原因？ |
| q10 | identifier | 1 | 1 | 2 | 2 | 1 | 3 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 用 kubectl port-forward 访问集群里的应用 |
| q11 | paraphrase | – | – | 4 | 53 | 1 | 14 | 5 | 1 | 2 | 2 | 2 | 2 | 2 | 2 | 1 | 1 | 1 | 1 | 1 | 2 | 怎么让集群外面的用户访问到我部署的应用？ |
| q15 | term | 1 | – | 9 | 2 | 3 | 2 | 2 | 2 | 5 | 5 | 4 | 5 | 4 | 5 | 4 | 2 | 4 | 2 | 4 | 2 | ConfigMap 和 Secret 有什么区别？ |
| q16 | howto | 111 | 36 | 12 | 15 | 42 | 4 | 7 | 22 | 5 | 5 | 6 | 6 | 5 | 5 | 8 | 13 | 8 | 9 | 5 | 6 | 怎么把配置文件以文件的形式挂载进 Pod？ |
| q20 | term | 1 | – | 8 | 5 | 2 | 1 | 1 | 2 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 什么时候该用 StatefulSet 而不是 Deployment？ |
| q22 | howto | 2 | – | 1 | 2 | 1 | 2 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | Job 执行完之后，怎么让它自动被清理掉？ |
| q23 | howto | 24 | – | 4 | 1 | 1 | 2 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 如何根据 CPU 使用率自动扩缩 Pod 的副本数？ |
| q24 | paraphrase | – | – | 88 | 136 | 17 | 90 | 101 | 18 | 48 | 63 | 61 | 62 | 66 | 63 | 24 | 14 | 24 | 17 | 30 | 27 | 访问量突然变大的时候，能不能让服务的实例数自己涨上去？ |
| q27 | howto | – | – | 2 | 3 | 3 | 15 | 3 | 3 | 3 | 3 | 3 | 3 | 3 | 3 | 2 | 2 | 2 | 2 | 2 | 2 | 怎么用网络策略限制 Pod 之间的访问？ |
| q28 | paraphrase | – | – | 5 | 183 | 67 | 64 | 96 | 57 | 163 | 164 | 175 | 97 | 175 | 164 | 108 | 123 | 108 | 106 | 112 | 46 | 只允许前端连后端数据库，别的 Pod 一律不让连，怎么做？ |
| q29 | troubleshoot | 1 | 3 | 1 | 6 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 集群里的 DNS 解析不了 Service 的名字，怎么排查？ |
| q30 | term | 12 | – | 1 | 6 | 1 | 2 | 2 | 1 | 3 | 3 | 3 | 3 | 3 | 3 | 2 | 1 | 2 | 1 | 1 | 1 | RBAC 里 Role 和 ClusterRole 有什么区别？ |
| q33 | howto | 142 | 155 | 2 | 10 | 1 | 7 | 3 | 1 | 3 | 3 | 3 | 3 | 3 | 3 | 1 | 1 | 1 | 1 | 1 | 2 | 用 kubeadm 搭建高可用的控制平面，要怎么做？ |
| q35 | howto | 17 | – | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 怎么备份和恢复 etcd 的数据？ |
| q39 | identifier | – | 1 | 3 | 2 | 1 | 3 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 用 kubectl logs 查看上一次崩溃的容器的日志 |
| q40 | term | 1 | 14 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | Pod 的 QoS 类有哪几种，是怎么划分的？ |
| q41 | identifier | 15 | 13 | 51 | 16 | 5 | 1 | 6 | 4 | 4 | 5 | 5 | 6 | 5 | 5 | 1 | 1 | 1 | 1 | 1 | 1 | Pod 的 restartPolicy 可以设成哪几种值，各有什么区别？ |
| q44 | identifier | – | 1 | 2 | 1 | 2 | 13 | 1 | 2 | 1 | 1 | 1 | 1 | 1 | 1 | 2 | 1 | 2 | 2 | 2 | 2 | kubectl create、kubectl expose 这类指令式命令，怎么用来创建、更新和删除对象？ |
| q47 | identifier | – | – | 3 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 控制平面组件的 --emulated-version 参数是做什么用的？ |
| q49 | troubleshoot | 1 | – | 12 | 1 | 4 | 1 | 1 | 3 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 3 | 1 | 1 | 1 | 1 | StatefulSet 里有个 Pod 一直起不来，后面的 Pod 也都没有创建，怎么排查？ |
| q50 | paraphrase | – | – | 2 | 1 | 5 | 1 | 1 | 3 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 想让同一个应用的几个副本分散到不同的可用区，别全挤在一处，怎么配置？ |
| q53 | paraphrase | – | – | 13 | 49 | 32 | 16 | 24 | 28 | 8 | 9 | 10 | 8 | 9 | 9 | 10 | 8 | 10 | 14 | 16 | 16 | 想监控每个控制平面组件自己是否健康，有没有现成的指标可以直接用？ |
| q55 | howto | 1 | – | 1 | 2 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 怎么用 Cilium 给集群提供网络策略支持？ |
| q56 | identifier | 1 | – | 1 | 2 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | ip-masq-agent 是做什么的，怎么配置它？ |
| q57 | troubleshoot | 1 | 2 | 1 | 4 | 2 | 1 | 1 | 2 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 用 YAML 文件创建 Secret 时报 base64 解码错误，是哪里写错了？ |
| q58 | paraphrase | 3 | 2 | 16 | 14 | 1 | 1 | 12 | 1 | 10 | 10 | 8 | 9 | 8 | 10 | 1 | 1 | 1 | 1 | 1 | 1 | 想给集群加一套自己的 API，又不想用 CRD，还有别的办法吗？ |
| q65 | term | 16 | – | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | kubelet 的 CPU 管理策略 none 和 static 有什么区别？ |
| q67 | troubleshoot | 8 | 2 | 1 | 2 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 给 Service 手动指定 ClusterIP 时提示这个 IP 已经被占用，怎么避免这种冲突？ |
| q69 | identifier | 18 | – | 1 | 1 | 1 | 2 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 怎么手动给一个 ServiceAccount 创建长期有效的 API 令牌 Secret？ |
| q70 | troubleshoot | 203 | – | 1 | 2 | 3 | 8 | 1 | 3 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 应用部署好了但运行不正常，先用哪些 kubectl 命令查看 Pod 和节点的情况？ |
| q73 | paraphrase | – | – | 1 | 3 | 1 | 4 | 8 | 1 | 2 | 3 | 3 | 3 | 3 | 3 | 1 | 1 | 1 | 1 | 1 | 1 | 前端程序要调用后端的接口，在集群里该怎么让它找到并连上后端？ |
| q74 | identifier | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | kubectl debug node 怎么用来进入节点排查问题？ |
| q75 | troubleshoot | – | 190 | 5 | 4 | 1 | 11 | 6 | 1 | 7 | 9 | 8 | 8 | 8 | 9 | 1 | 1 | 1 | 1 | 1 | 1 | 升级 Kubernetes 之后，原来的 YAML 报错说找不到对应的 API 版本，怎么办？ |
| q76 | howto | 1 | – | 1 | 1 | 47 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 怎么在 Kubernetes 上部署一个 ZooKeeper 集群？ |
| q77 | term | – | – | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 混合版本代理是什么，解决什么问题？ |
| q80 | paraphrase | – | – | 5 | 71 | 2 | 28 | 25 | 2 | 12 | 14 | 25 | 16 | 24 | 14 | 2 | 2 | 2 | 2 | 2 | 2 | 集群里的服务之间想用 HTTPS 通信，证书能让 Kubernetes 帮忙签发吗？ |
| q82 | troubleshoot | 75 | – | 1 | 163 | 4 | 56 | 2 | 4 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | kubectl 连不上集群，一直报连接被拒绝或者超时，怎么排查？ |
| q83 | identifier | 1 | – | 1 | 1 | 1 | 2 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | Pod 里的 ephemeral 卷（通用临时卷）怎么用，它和 emptyDir 有什么不同？ |
| q84 | paraphrase | 9 | – | 2 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 跑低延迟的计算任务时，想让分到的 CPU 和加速卡都在同一个 NUMA 节点上，kubelet 能做到吗？ |
| q86 | term | 47 | 142 | 1 | 6 | 2 | 3 | 3 | 2 | 1 | 1 | 1 | 2 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | kubeadm init 的各个阶段（phase）是什么，能不能只执行其中一部分？ |
| q92 | troubleshoot | 5 | 118 | 13 | 23 | 1 | 3 | 8 | 1 | 7 | 7 | 7 | 7 | 7 | 7 | 3 | 2 | 3 | 2 | 2 | 2 | Pod 状态一直显示 Init:0/2，卡在初始化阶段，怎么排查？ |
| q94 | term | – | – | 1 | 11 | 2 | 3 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 2 | 1 | 1 | 1 | 1 | Kubernetes 的控制面和工作节点各自要用到哪些端口和协议？ |
| q95 | howto | – | – | 1 | 2 | 9 | 1 | 1 | 3 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 怎么限制容器里的程序只能使用必要的系统调用？ |
| q96 | identifier | 1 | – | 1 | 2 | 2 | 1 | 2 | 1 | 2 | 1 | 1 | 2 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | LimitRange 的 default 和 defaultRequest 怎么写，才能给没声明资源的容器设上默认的 CPU 请求和限制？ |
| q99 | troubleshoot | 4 | – | 1 | 82 | 1 | 6 | 4 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | Pod 被别的 Pod 抢占后赶走了，这是什么机制，怎么避免？ |
| q100 | term | 1 | 4 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 编组调度（Gang Scheduling）是什么？ |
