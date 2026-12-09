# Evaluation: heldout half

- date: 2026-12-09
- labels: `eval/k8s-zh/questions.md`, digest `33144393e78bc606`; 58 questions in this half
- subset: only the questions added after `split-2.json`; the rest of this half is left out
- split: `eval/k8s-zh/split-3.json`, seed 20261209; extends `split-2.json` (digest `32160490d331d99a`)
- index: `data/k8s-zh.db`, 1697 files
- weights: `config/strategy_weights.json`, digest `68304e49e44b5c6d`; configured unit_share 0.5, segmenter jieba
- vectors: `BAAI/bge-small-zh-v1.5@7999e1d3359715c523056ef9478215996d62a620`, 17574 chunks, top 100 files per question; question form instruction
- graph: 162 linked entities, 1387 links, glossary `reference/glossary`, digest `2bbe8956d5fe0bc4`
- other weights: `searched-vector` = `eval/k8s-zh/search/vector-best.json` (digest `5c0a44186660a9d8`, unit_share 0.75, vector on)

Held-out half: these are the numbers to report. Nothing is to be chosen from them.

NDCG@10 is the objective; MRR, Hit@1, Hit@10 and P@10 are tripwires. ties@1 counts questions whose first place was shared and then broken by path. W/T/L compares each system's NDCG@10 question by question with the configured weights at unit_share 0.5: on a few dozen questions, a gap in the means that rests on two or three questions is not a finding. p is a two-sided sign test on the wins and losses, ties left out; with many rows, some small p values are expected by chance.

| system | unit_share | NDCG@10 | MRR | Hit@1 | Hit@10 | P@10 | ties@1 | W/T/L | p |
|---|---|---|---|---|---|---|---|---|---|
| file_name | – | 0.167 | 0.264 | 0.207 | 0.414 | 0.048 | 35/58 | 2/7/49 | < 0.001 |
| file_path | – | 0.007 | 0.015 | 0.000 | 0.034 | 0.003 | 34/58 | 0/6/52 | < 0.001 |
| section | 0.5 | 0.466 | 0.576 | 0.448 | 0.793 | 0.150 | 7/58 | 9/11/38 | < 0.001 |
| section | 0.75 | 0.482 | 0.584 | 0.448 | 0.793 | 0.157 | 10/58 | 10/12/36 | < 0.001 |
| section | 1 | 0.483 | 0.572 | 0.466 | 0.810 | 0.160 | 19/58 | 13/10/35 | 0.002 |
| fts | 0.5 | 0.514 | 0.606 | 0.466 | 0.914 | 0.181 | 7/58 | 11/8/39 | < 0.001 |
| fts | 0.75 | 0.559 | 0.666 | 0.534 | 0.897 | 0.183 | 5/58 | 14/6/38 | 0.001 |
| fts | 1 | 0.540 | 0.631 | 0.483 | 0.897 | 0.183 | 12/58 | 13/6/39 | < 0.001 |
| vector | – | 0.619 | 0.737 | 0.621 | 0.897 | 0.195 | 0/58 | 29/6/23 | 0.49 |
| graph | – | 0.129 | 0.220 | 0.172 | 0.310 | 0.048 | 6/58 | 3/7/48 | < 0.001 |
| rrf | 0.5 | 0.423 | 0.529 | 0.414 | 0.741 | 0.152 | 0/58 | 7/9/42 | < 0.001 |
| rrf | 0.75 | 0.423 | 0.542 | 0.431 | 0.741 | 0.150 | 0/58 | 6/8/44 | < 0.001 |
| rrf | 1 | 0.387 | 0.508 | 0.379 | 0.724 | 0.140 | 0/58 | 4/10/44 | < 0.001 |
| weights | 0.5 | 0.628 | 0.707 | 0.586 | 0.897 | 0.205 | 0/58 | – | – |
| weights | 0.75 | 0.646 | 0.732 | 0.621 | 0.931 | 0.209 | 0/58 | 23/24/11 | 0.06 |
| weights | 1 | 0.641 | 0.732 | 0.621 | 0.931 | 0.207 | 2/58 | 24/18/16 | 0.27 |
| weights+vector | 0.5 | 0.686 | 0.798 | 0.707 | 0.948 | 0.212 | 0/58 | 35/7/16 | 0.01 |
| weights+vector | 0.75 | 0.681 | 0.798 | 0.707 | 0.948 | 0.209 | 0/58 | 33/7/18 | 0.05 |
| weights+vector | 1 | 0.675 | 0.797 | 0.707 | 0.948 | 0.209 | 0/58 | 32/7/19 | 0.09 |
| weights+graph | 0.5 | 0.601 | 0.667 | 0.534 | 0.862 | 0.202 | 0/58 | 13/29/16 | 0.71 |
| weights+graph | 0.75 | 0.614 | 0.692 | 0.569 | 0.862 | 0.202 | 0/58 | 26/14/18 | 0.29 |
| weights+graph | 1 | 0.605 | 0.712 | 0.603 | 0.862 | 0.191 | 0/58 | 24/13/21 | 0.77 |
| weights:searched-vector | – | 0.679 | 0.751 | 0.621 | 0.948 | 0.217 | 0/58 | 30/14/14 | 0.02 |

## Rank fusion over chosen paths

Each row fuses only the paths it names (segmenter jieba); W/T/L and p compare it with the configured weights, as above.

| paths | unit_share | NDCG@10 | MRR | Hit@1 | Hit@10 | P@10 | W/T/L | p |
|---|---|---|---|---|---|---|---|---|
| section+fts | 0.5 | 0.587 | 0.649 | 0.517 | 0.879 | 0.193 | 20/11/27 | 0.38 |
| section+fts | 0.75 | 0.618 | 0.712 | 0.603 | 0.879 | 0.195 | 23/13/22 | 1.00 |
| section+fts | 1 | 0.611 | 0.690 | 0.603 | 0.862 | 0.193 | 25/10/23 | 0.89 |
| section+fts+graph | 0.5 | 0.435 | 0.469 | 0.328 | 0.845 | 0.178 | 11/6/41 | < 0.001 |
| section+fts+graph | 0.75 | 0.436 | 0.475 | 0.310 | 0.845 | 0.178 | 11/6/41 | < 0.001 |
| section+fts+graph | 1 | 0.423 | 0.465 | 0.328 | 0.828 | 0.166 | 12/7/39 | < 0.001 |
| section+fts+vector | 0.5 | 0.678 | 0.755 | 0.638 | 0.966 | 0.216 | 34/9/15 | 0.009 |
| section+fts+vector | 0.75 | 0.694 | 0.780 | 0.690 | 0.966 | 0.221 | 37/9/12 | < 0.001 |
| section+fts+vector | 1 | 0.681 | 0.765 | 0.655 | 0.948 | 0.217 | 34/10/14 | 0.006 |

## Pairs compared

Each row compares two systems named before the run (segmenter jieba): W/T/L counts the questions on which the first scored a higher, equal or lower NDCG@10 than the second.

| first | second | NDCG@10 first | NDCG@10 second | W/T/L | p |
|---|---|---|---|---|---|
| rrf:section+fts+vector u=1 | rrf:section+fts u=1 | 0.681 | 0.611 | 34/14/10 | < 0.001 |
| weights u=0.5 | rrf u=0.5 | 0.628 | 0.423 | 42/9/7 | < 0.001 |
| weights-section u=0.5 | weights u=0.5 | 0.528 | 0.628 | 11/8/39 | < 0.001 |
| weights-fts u=0.5 | weights u=0.5 | 0.459 | 0.628 | 7/14/37 | < 0.001 |
| weights+vector u=0.5 | weights u=0.5 | 0.686 | 0.628 | 35/7/16 | 0.01 |
| weights+vector-semantic u=0.5 | weights+vector u=0.5 | 0.727 | 0.686 | 25/18/15 | 0.15 |
| weights:searched-vector | weights+vector u=0.5 | 0.679 | 0.686 | 23/16/19 | 0.64 |
| weights+graph u=0.5 | weights u=0.5 | 0.601 | 0.628 | 13/29/16 | 0.71 |
| rrf:section+fts+graph u=1 | rrf:section+fts u=1 | 0.423 | 0.611 | 7/14/37 | < 0.001 |

## Ablation (unit_share 0.5)

Each row switches one component off and keeps everything else. A path is switched off by taking out its rates, so a file that only it found leaves the candidates; the other weights are not rescaled. A profile is dropped from the max-merge. W/T/L counts the questions on which the system without the component scored a higher, equal or lower NDCG@10 than the system it was taken from: its losses are the questions the component helped, listed under "worse without".

| system | switched off | kind | NDCG@10 with | NDCG@10 without | change | W/T/L | p | worse without | better without |
|---|---|---|---|---|---|---|---|---|---|
| weights | file_name | path | 0.628 | 0.624 | -0.004 | 13/24/21 | 0.23 | q102, q106, q107, q108, q116, q118, q123, q124, q125, q128, q129, q132, q133, q136, q140, q141, q147, q149, q151, q152, q158 | q104, q110, q113, q117, q120, q121, q122, q131, q134, q153, q156, q159, q160 |
| weights | file_path | path | 0.628 | 0.633 | +0.005 | 5/49/4 | 1.00 | q120, q123, q125, q131 | q108, q110, q111, q117, q122 |
| weights | section | path | 0.628 | 0.528 | -0.101 | 11/8/39 | < 0.001 | q101, q102, q103, q105, q108, q110, q113, q114, q116, q118, q119, q121, q123, q124, q125, q126, q128, q130, q131, q132, q133, q135, q136, q138, q139, q140, q141, q143, q146, q147, q149, q151, q152, q153, q154, q155, q156, q157, q158 | q104, q106, q107, q109, q112, q120, q122, q134, q137, q159, q160 |
| weights | fts | path | 0.628 | 0.459 | -0.169 | 7/14/37 | < 0.001 | q101, q103, q104, q105, q106, q108, q110, q112, q113, q115, q118, q119, q120, q121, q122, q124, q125, q130, q131, q132, q133, q134, q136, q137, q138, q139, q146, q148, q151, q152, q153, q154, q156, q157, q158, q159, q160 | q102, q107, q140, q141, q147, q149, q155 |
| weights | balanced | profile | 0.628 | 0.628 | +0.000 | 0/58/0 | 1.00 | – | – |
| weights | multi | profile | 0.628 | 0.628 | +0.000 | 0/58/0 | 1.00 | – | – |
| weights | precise | profile | 0.628 | 0.627 | -0.001 | 6/44/8 | 0.79 | q107, q108, q118, q123, q124, q125, q132, q152 | q106, q110, q113, q122, q131, q134 |
| weights | semantic | profile | 0.628 | 0.628 | +0.000 | 0/58/0 | 1.00 | – | – |
| weights+vector | file_name | path | 0.686 | 0.683 | -0.003 | 5/46/7 | 0.77 | q106, q111, q115, q135, q149, q152, q158 | q109, q110, q147, q154, q159 |
| weights+vector | file_path | path | 0.686 | 0.686 | +0.000 | 1/55/2 | 1.00 | q152, q159 | q122 |
| weights+vector | section | path | 0.686 | 0.674 | -0.012 | 8/34/16 | 0.15 | q101, q110, q115, q118, q120, q121, q133, q135, q143, q146, q147, q149, q151, q152, q158, q159 | q107, q109, q112, q122, q124, q130, q136, q154 |
| weights+vector | fts | path | 0.686 | 0.632 | -0.054 | 5/28/25 | < 0.001 | q102, q103, q106, q109, q110, q113, q115, q117, q118, q120, q121, q128, q133, q135, q138, q139, q146, q147, q149, q151, q152, q154, q157, q158, q159 | q101, q122, q124, q130, q140 |
| weights+vector | vector | path | 0.686 | 0.628 | -0.057 | 16/7/35 | 0.01 | q101, q102, q103, q107, q108, q109, q110, q111, q112, q113, q117, q120, q122, q123, q124, q128, q131, q132, q134, q137, q138, q140, q141, q143, q146, q147, q148, q149, q150, q152, q154, q155, q156, q158, q160 | q104, q105, q106, q115, q118, q121, q125, q126, q130, q133, q135, q136, q139, q151, q153, q159 |
| weights+vector | balanced | profile | 0.686 | 0.686 | +0.000 | 0/58/0 | 1.00 | – | – |
| weights+vector | multi | profile | 0.686 | 0.686 | +0.000 | 0/58/0 | 1.00 | – | – |
| weights+vector | precise | profile | 0.686 | 0.683 | -0.003 | 0/57/1 | 1.00 | q118 | – |
| weights+vector | semantic | profile | 0.686 | 0.727 | +0.041 | 25/18/15 | 0.15 | q107, q109, q111, q122, q131, q140, q143, q146, q147, q148, q149, q152, q154, q156, q158 | q101, q103, q104, q105, q106, q108, q112, q113, q115, q117, q118, q121, q124, q125, q126, q128, q130, q132, q133, q136, q138, q139, q151, q153, q159 |
| weights+graph | file_name | path | 0.601 | 0.598 | -0.003 | 18/22/18 | 1.00 | q102, q106, q107, q114, q115, q116, q123, q124, q125, q128, q129, q130, q133, q136, q141, q147, q149, q158 | q104, q110, q113, q117, q118, q120, q121, q122, q131, q134, q140, q143, q152, q153, q154, q156, q159, q160 |
| weights+graph | file_path | path | 0.601 | 0.602 | +0.002 | 3/51/4 | 1.00 | q123, q125, q131, q134 | q106, q108, q110 |
| weights+graph | section | path | 0.601 | 0.491 | -0.110 | 9/13/36 | < 0.001 | q101, q102, q103, q104, q105, q106, q110, q113, q114, q116, q119, q121, q123, q124, q125, q126, q128, q130, q131, q132, q133, q135, q136, q138, q139, q140, q141, q143, q146, q147, q149, q153, q155, q156, q158, q160 | q107, q108, q112, q117, q118, q120, q122, q134, q151 |
| weights+graph | fts | path | 0.601 | 0.414 | -0.187 | 4/16/38 | < 0.001 | q101, q103, q104, q105, q106, q110, q112, q113, q115, q117, q118, q119, q120, q121, q122, q123, q124, q125, q128, q130, q131, q132, q133, q134, q136, q138, q139, q143, q146, q149, q151, q152, q153, q154, q155, q158, q159, q160 | q102, q107, q140, q141 |
| weights+graph | graph | path | 0.601 | 0.628 | +0.027 | 16/29/13 | 0.71 | q101, q107, q117, q118, q120, q130, q134, q140, q149, q152, q153, q154, q156 | q102, q106, q108, q128, q132, q133, q137, q138, q143, q146, q147, q148, q151, q158, q159, q160 |
| weights+graph | balanced | profile | 0.601 | 0.601 | +0.000 | 0/58/0 | 1.00 | – | – |
| weights+graph | multi | profile | 0.601 | 0.609 | +0.008 | 11/44/3 | 0.06 | q118, q130, q134 | q106, q108, q120, q128, q133, q143, q147, q155, q158, q159, q160 |
| weights+graph | precise | profile | 0.601 | 0.567 | -0.034 | 10/19/29 | 0.003 | q101, q103, q104, q106, q115, q119, q121, q122, q123, q124, q125, q128, q129, q130, q132, q133, q134, q136, q138, q141, q143, q146, q147, q149, q151, q153, q155, q158, q160 | q102, q110, q113, q117, q118, q120, q140, q152, q154, q159 |
| weights+graph | semantic | profile | 0.601 | 0.601 | +0.000 | 0/58/0 | 1.00 | – | – |

## NDCG@10 by question type (unit_share 0.5)

| system | howto (12) | identifier (12) | paraphrase (11) | term (11) | troubleshoot (12) |
|---|---|---|---|---|---|
| file_name | 0.184 | 0.121 | 0.115 | 0.277 | 0.145 |
| file_path | 0.011 | 0.000 | 0.000 | 0.022 | 0.000 |
| section | 0.416 | 0.625 | 0.174 | 0.678 | 0.428 |
| fts | 0.394 | 0.650 | 0.343 | 0.672 | 0.512 |
| vector | 0.572 | 0.789 | 0.419 | 0.794 | 0.518 |
| graph | 0.121 | 0.120 | 0.053 | 0.351 | 0.013 |
| rrf | 0.415 | 0.385 | 0.189 | 0.736 | 0.395 |
| weights | 0.537 | 0.747 | 0.375 | 0.859 | 0.622 |
| weights+vector | 0.654 | 0.805 | 0.503 | 0.858 | 0.608 |
| weights+graph | 0.534 | 0.784 | 0.301 | 0.850 | 0.530 |
| weights:searched-vector | 0.648 | 0.745 | 0.467 | 0.835 | 0.696 |
| weights-file_name | 0.522 | 0.777 | 0.365 | 0.857 | 0.600 |
| weights-file_path | 0.555 | 0.745 | 0.375 | 0.867 | 0.623 |
| weights-section | 0.473 | 0.589 | 0.331 | 0.724 | 0.521 |
| weights-fts | 0.483 | 0.564 | 0.208 | 0.645 | 0.388 |
| weights-balanced | 0.537 | 0.747 | 0.375 | 0.859 | 0.622 |
| weights-multi | 0.537 | 0.747 | 0.375 | 0.859 | 0.622 |
| weights-precise | 0.539 | 0.750 | 0.363 | 0.864 | 0.617 |
| weights-semantic | 0.537 | 0.747 | 0.375 | 0.859 | 0.622 |
| weights+vector-file_name | 0.647 | 0.801 | 0.500 | 0.857 | 0.607 |
| weights+vector-file_path | 0.654 | 0.805 | 0.503 | 0.859 | 0.607 |
| weights+vector-section | 0.616 | 0.798 | 0.502 | 0.866 | 0.589 |
| weights+vector-fts | 0.593 | 0.792 | 0.414 | 0.791 | 0.565 |
| weights+vector-vector | 0.537 | 0.747 | 0.375 | 0.859 | 0.622 |
| weights+vector-balanced | 0.654 | 0.805 | 0.503 | 0.858 | 0.608 |
| weights+vector-multi | 0.654 | 0.805 | 0.503 | 0.858 | 0.608 |
| weights+vector-precise | 0.654 | 0.805 | 0.489 | 0.858 | 0.608 |
| weights+vector-semantic | 0.670 | 0.804 | 0.549 | 0.880 | 0.729 |
| weights+graph-file_name | 0.540 | 0.818 | 0.299 | 0.819 | 0.505 |
| weights+graph-file_path | 0.536 | 0.784 | 0.301 | 0.850 | 0.536 |
| weights+graph-section | 0.483 | 0.611 | 0.251 | 0.732 | 0.378 |
| weights+graph-fts | 0.401 | 0.609 | 0.122 | 0.684 | 0.253 |
| weights+graph-graph | 0.537 | 0.747 | 0.375 | 0.859 | 0.622 |
| weights+graph-balanced | 0.534 | 0.784 | 0.301 | 0.850 | 0.530 |
| weights+graph-multi | 0.544 | 0.778 | 0.307 | 0.870 | 0.542 |
| weights+graph-precise | 0.499 | 0.756 | 0.282 | 0.840 | 0.458 |
| weights+graph-semantic | 0.534 | 0.784 | 0.301 | 0.850 | 0.530 |

## Per question (unit_share 0.5)

Rank of the first relevant page; – means no relevant page was retrieved at all.

| id | type | file_name | file_path | section | fts | vector | graph | rrf | weights | weights+vector | weights+graph | weights:searched-vector | question |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| q101 | term | – | – | 1 | 3 | 2 | 1 | 2 | 1 | 2 | 1 | 1 | 什么是存储类（StorageClass），动态制备持久卷时它起什么作用？ |
| q102 | howto | 1 | – | 1 | 5 | 2 | 4 | 2 | 3 | 2 | 2 | 2 | 怎么彻底删除一个 StatefulSet，连同它的 Pod 和持久卷一起清理掉？ |
| q103 | paraphrase | – | – | 64 | 10 | 12 | – | 26 | 9 | 6 | 9 | 6 | 我发给集群的请求，Kubernetes 是靠什么来决定放行还是拒绝的？ |
| q104 | identifier | 147 | 154 | 1 | 1 | 1 | – | 2 | 2 | 1 | 2 | 1 | 用 kubeadm 搭集群时，怎么用 KubeletConfiguration 统一配置所有节点上的 kubelet，又给个别节点单独设参数？ |
| q105 | troubleshoot | – | – | 3 | 1 | 36 | – | 4 | 1 | 23 | 1 | 4 | 升级 Kubernetes 以后，监控里原来用的某个组件指标不见了，怎么把它找回来？ |
| q106 | howto | 9 | 23 | 2 | 1 | 1 | 51 | 2 | 1 | 1 | 1 | 1 | 怎么让一个 Pod 里的部分容器独占 CPU 和内存，其余容器共用 Pod 里剩下的资源？ |
| q107 | term | 1 | – | 2 | 2 | 1 | 1 | 1 | 2 | 2 | 2 | 2 | Operator 模式是什么，它和定制资源、控制器是什么关系？ |
| q108 | troubleshoot | 117 | – | 2 | 2 | 1 | – | 39 | 5 | 1 | 12 | 1 | 运行 kubectl 时报“找不到身份验证提供商”（No Auth Provider Found），该怎么处理？ |
| q109 | paraphrase | – | – | 32 | 8 | 10 | – | 70 | 24 | 7 | 42 | 17 | 想让调度器尽量把 Pod 塞满少数几台节点，好空出整台机器来省钱，该怎么配置？ |
| q110 | identifier | 55 | 142 | 1 | 1 | 1 | – | 1 | 1 | 1 | 1 | 2 | 怎么用 kubeadm init phase certs etcd-ca 和 kubeadm init phase etcd local 搭一个三成员的外部 etcd 集群？ |
| q111 | howto | 107 | – | 18 | 16 | 2 | – | 27 | 12 | 2 | 25 | 2 | 怎么限制一个命名空间里最多只能运行多少个 Pod？ |
| q112 | paraphrase | – | – | 47 | 1 | 1 | – | 5 | 2 | 1 | 2 | 3 | 怎么防止某个团队在自己的命名空间里申请过多的存储空间？ |
| q113 | identifier | 49 | 143 | 1 | 1 | 2 | – | 1 | 1 | 1 | 1 | 1 | kubeadm init 的 --control-plane-endpoint 参数是做什么的，什么时候必须设置它？ |
| q114 | term | 1 | – | 5 | 4 | 1 | 97 | 1 | 1 | 1 | 1 | 1 | Kubelet Pods API 是什么，节点上的组件为什么要用它，而不是去问 API 服务器？ |
| q115 | troubleshoot | 60 | 12 | 14 | 1 | 23 | 66 | 1 | 1 | 8 | 1 | 1 | kubectl describe node 里出现了 MaintenancePlanned 或 DrainInProgress 这样的状况，代表什么意思？ |
| q116 | identifier | 2 | – | 1 | 1 | 1 | – | 1 | 1 | 1 | 1 | 1 | emptyDir 卷的 mode 字段怎么用来设置卷目录的权限？ |
| q117 | howto | – | 120 | 14 | 10 | 11 | 22 | 76 | 11 | 4 | 7 | 10 | 手上有好几个集群，怎么让 kubectl 在它们之间方便地切换？ |
| q118 | paraphrase | 1 | – | 2 | 1 | 1 | 1 | 5 | 1 | 1 | 1 | 1 | 节点开了交换分区，挂进 Pod 的 Secret 会不会被换出、写到磁盘上？ |
| q119 | term | 1 | – | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | RBAC 里有哪些可能导致权限提升（提权）的风险？ |
| q120 | identifier | – | 29 | 6 | 2 | 1 | 1 | 6 | 3 | 1 | 1 | 3 | 怎么用 ResourceClaimTemplate 给 Pod 申请一块 GPU 之类的设备？ |
| q121 | troubleshoot | 2 | – | 1 | 1 | 1 | – | 1 | 1 | 1 | 1 | 1 | 节点上 kubelet 的客户端证书快到期了，怎么让它自动轮换，免得节点因为证书过期掉线？ |
| q122 | term | 17 | – | 2 | 1 | 1 | – | 4 | 1 | 1 | 1 | 1 | Metrics API 和 Metrics Server 是什么，kubectl top 和 HPA 用的资源数据是从哪来的？ |
| q123 | howto | 1 | 3 | 1 | 2 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 怎么把用户名和密码放进 Secret，再以环境变量或文件的形式交给容器使用？ |
| q124 | paraphrase | 13 | – | 6 | 1 | 1 | – | 2 | 1 | 1 | 1 | 1 | YAML 里 CPU 写 0.5 和写 500m 一样吗？内存写 128M 和 128Mi 差多少？ |
| q125 | identifier | 5 | 131 | 1 | 1 | 1 | 24 | 2 | 1 | 1 | 1 | 1 | 怎么用 kubectl get pods 的 jsonpath 输出，列出集群里所有容器正在用的镜像？ |
| q126 | term | 146 | 138 | 1 | 2 | 1 | – | 1 | 1 | 1 | 1 | 1 | kubeadm 默认把证书、kubeconfig 文件和静态 Pod 清单放在哪些目录？ |
| q127 | paraphrase | – | – | 17 | 64 | 20 | – | 32 | 35 | 19 | 37 | 17 | 集群搭好以后还缺网络、DNS、图形界面这些功能，有哪些现成的扩展组件可以装？ |
| q128 | howto | 134 | 145 | 4 | 5 | 2 | – | 1 | 2 | 1 | 2 | 1 | 用 kubeadm 把新节点加入集群时，怎么确保它连上的是真正的控制面，而不是冒充的服务器？ |
| q129 | howto | 1 | – | 1 | 1 | 1 | 6 | 1 | 1 | 1 | 1 | 1 | 怎么在集群里部署 Konnectivity 服务，让 API 服务器通过它访问节点？ |
| q130 | identifier | 6 | – | 1 | 5 | 1 | 1 | 7 | 2 | 2 | 2 | 2 | 怎么给 resourceclaims/status 子资源配置 RBAC，让 DRA 驱动只能更新自己所在节点上的申领状态？ |
| q131 | troubleshoot | 138 | 149 | 3 | 4 | 1 | – | 22 | 4 | 1 | 4 | 2 | 给 kubeadm 集群加新节点时，kubeadm join 报令牌无效，原来的加入令牌过期了怎么办？ |
| q132 | paraphrase | 143 | 307 | 3 | 10 | 1 | – | 18 | 2 | 1 | 3 | 1 | 不装 kubectl，能不能直接用 curl 之类的工具调用集群的 API？ |
| q133 | term | 2 | – | 1 | 1 | 1 | – | 1 | 1 | 1 | 2 | 1 | kubelet 的内存管理器（Memory Manager）是做什么的，它的 Static 策略怎么分配内存？ |
| q134 | identifier | 4 | 120 | 30 | 1 | 1 | 2 | 14 | 1 | 1 | 1 | 1 | kubectl get 的 --field-selector 怎么写，能按哪些字段筛选，比如只看 Running 的 Pod？ |
| q135 | howto | 13 | 172 | 1 | 3 | 3 | – | 1 | 1 | 1 | 1 | 1 | 用 kubeadm 搭的集群里，Windows 工作节点要怎么升级？ |
| q136 | troubleshoot | 1 | – | 1 | 2 | 1 | – | 1 | 1 | 1 | 1 | 1 | 在 Mac 上照着教程开启了 kubectl 的 bash 自动补全，按 Tab 却没有反应，怎么回事？ |
| q137 | troubleshoot | – | – | 62 | 2 | 1 | – | 35 | 3 | 1 | 16 | 1 | Pod 调度到节点后一直卡在等待卷挂接，那台节点上已经挂了很多云盘，是不是有数量上限？ |
| q138 | troubleshoot | – | – | 2 | 4 | 1 | – | 1 | 1 | 1 | 2 | 1 | 集群升级后原来的 PodSecurityPolicy 不起作用了，现在该用什么来替代？ |
| q139 | term | – | – | 7 | 1 | 3 | – | 1 | 1 | 1 | 1 | 1 | 调度策略里的 predicates 和 priorities 现在还能用吗，被什么取代了？ |
| q140 | paraphrase | 1 | – | 1 | 5 | 1 | 1 | 1 | 4 | 1 | 3 | 2 | 用 DRA 分配设备时，描述“有哪些设备”“设备分成哪几类”和“Pod 要哪种设备”的分别是哪些 API 对象？ |
| q141 | identifier | 1 | – | 1 | 2 | 1 | 18 | 2 | 1 | 1 | 1 | 1 | 怎么打开 EventedPLEG 特性，让 kubelet 改用 CRI 事件而不是轮询来获取容器状态？ |
| q143 | howto | – | – | 1 | 47 | 5 | – | 28 | 1 | 2 | 3 | 1 | 一个环境变量的值想用另外几个环境变量拼出来，在 Pod 的配置里怎么写？ |
| q145 | troubleshoot | – | – | 372 | 56 | 34 | 23 | 223 | 88 | 39 | 76 | 82 | 删掉一个 Deployment 以后，它创建的 ReplicaSet 和 Pod 却还留着，这是怎么回事？ |
| q146 | term | 9 | – | 1 | 1 | 1 | – | 1 | 1 | 1 | 1 | 1 | kubelet 的拓扑管理器、CPU 管理器、内存管理器和设备管理器各自负责什么？ |
| q147 | howto | 1 | – | 2 | 1 | 1 | 4 | 1 | 1 | 1 | 1 | 1 | 怎么在应用容器启动之前，先用一个 Init 容器把网页文件下载到共享卷里？ |
| q148 | paraphrase | – | – | – | 2 | 2 | – | 39 | 2 | 2 | 34 | 3 | 有个缓存服务只该跑在装了固态硬盘的机器上，而且每台这样的机器都要跑一份，怎么部署？ |
| q149 | identifier | 6 | – | 1 | 1 | 1 | 4 | 2 | 1 | 1 | 1 | 1 | 安装 DRA 驱动之后，怎么用 kubectl get resourceslices 确认驱动已经把设备发布出来了？ |
| q150 | paraphrase | – | – | 21 | 166 | 4 | – | 36 | 66 | 4 | 76 | 4 | 集群准备上线了，安全方面有哪些事项需要逐项核对？ |
| q151 | troubleshoot | 1 | – | 1 | 1 | 2 | 3 | 1 | 1 | 1 | 1 | 1 | Pod 被驱逐了，事件里说是临时存储（ephemeral-storage）用量超过了限制，这是怎么回事？ |
| q152 | term | 9 | 5 | 2 | 3 | 1 | 1 | 1 | 1 | 1 | 1 | 2 | EndpointSlice 是什么，它和 Service 是什么关系？ |
| q153 | identifier | – | – | 1 | 1 | 1 | 5 | 9 | 1 | 1 | 1 | 2 | 怎么用 DRA 的设备污点（DeviceTaintRule）把一块出故障的设备隔离出去？ |
| q154 | howto | 5 | – | 5 | 4 | 2 | 2 | 10 | 3 | 2 | 2 | 3 | 怎么让 API 服务器连接 kubelet 时校验 kubelet 的服务证书？ |
| q155 | troubleshoot | – | – | 1 | 5 | 1 | 64 | 8 | 3 | 1 | 3 | 1 | 节点上的系统进程和 kubelet 被 Pod 挤得没有资源，节点变得很不稳定，怎么给它们预留资源？ |
| q156 | identifier | – | – | 1 | 8 | 1 | 31 | 31 | 4 | 1 | 3 | 3 | 怎么用 kubectl rollout history 和 kubectl rollout undo 把 DaemonSet 回滚到某个历史版本？ |
| q157 | term | – | – | 1 | 1 | 2 | 1 | 3 | 1 | 1 | 1 | 1 | 什么是节点自注册，kubelet 是怎么把所在的机器注册成集群节点的？ |
| q158 | paraphrase | 7 | – | 2 | 1 | 2 | – | 3 | 1 | 1 | 5 | 1 | 给 Pod 的安全要求分成宽松、基本、严格三档，每一档具体禁止了哪些设置？ |
| q159 | troubleshoot | 28 | 13 | 7 | 1 | 5 | 45 | 1 | 1 | 4 | 1 | 2 | 节点失联后，上面 StatefulSet 的 Pod 一直卡在 Terminating 或 Unknown 状态，怎么处理？ |
| q160 | howto | – | 19 | 5 | 1 | 1 | – | 1 | 2 | 1 | 2 | 1 | 怎么给 Pod 开启用户命名空间，让容器里的 root 用户在宿主机上没有特权？ |
