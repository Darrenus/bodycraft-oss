# Evaluation: tuning half

- date: 2026-12-07
- labels: `eval/k8s-zh/questions.md`, digest `32160490d331d99a`; 50 questions in this half
- split: `eval/k8s-zh/split-2.json`, seed 20261207; extends `split.json` (digest `b4cad2cf01d023e5`)
- index: `data/k8s-zh.db`, 1697 files
- weights: `config/strategy_weights.json`, digest `68304e49e44b5c6d`; configured unit_share 0.5, segmenter jieba

NDCG@10 is the objective; MRR, Hit@1, Hit@10 and P@10 are tripwires. ties@1 counts questions whose first place was shared and then broken by path. W/T/L compares each system's NDCG@10 question by question with the configured weights at unit_share 0.5: on a few dozen questions, a gap in the means that rests on two or three questions is not a finding. p is a two-sided sign test on the wins and losses, ties left out; with many rows, some small p values are expected by chance.

| system | unit_share | NDCG@10 | MRR | Hit@1 | Hit@10 | P@10 | ties@1 | W/T/L | p |
|---|---|---|---|---|---|---|---|---|---|
| file_name | – | 0.202 | 0.321 | 0.280 | 0.400 | 0.060 | 29/50 | 2/7/41 | < 0.001 |
| file_path | – | 0.072 | 0.126 | 0.080 | 0.180 | 0.026 | 26/50 | 1/4/45 | < 0.001 |
| section | 0 | 0.501 | 0.618 | 0.460 | 0.880 | 0.154 | 8/50 | 13/12/25 | 0.07 |
| section | 0.25 | 0.539 | 0.655 | 0.540 | 0.900 | 0.168 | 8/50 | 15/11/24 | 0.20 |
| section | 0.5 | 0.528 | 0.640 | 0.520 | 0.860 | 0.164 | 9/50 | 12/12/26 | 0.03 |
| section | 0.75 | 0.523 | 0.636 | 0.520 | 0.900 | 0.164 | 9/50 | 12/10/28 | 0.02 |
| section | 1 | 0.514 | 0.628 | 0.500 | 0.880 | 0.162 | 20/50 | 11/9/30 | 0.004 |
| fts | 0 | 0.327 | 0.386 | 0.240 | 0.720 | 0.132 | 29/50 | 3/7/40 | < 0.001 |
| fts | 0.25 | 0.397 | 0.470 | 0.340 | 0.760 | 0.150 | 7/50 | 5/9/36 | < 0.001 |
| fts | 0.5 | 0.422 | 0.504 | 0.340 | 0.760 | 0.150 | 7/50 | 5/9/36 | < 0.001 |
| fts | 0.75 | 0.438 | 0.518 | 0.360 | 0.800 | 0.160 | 8/50 | 7/9/34 | < 0.001 |
| fts | 1 | 0.435 | 0.517 | 0.360 | 0.800 | 0.156 | 14/50 | 9/9/32 | < 0.001 |
| rrf | 0 | 0.479 | 0.600 | 0.480 | 0.820 | 0.162 | 0/50 | 11/9/30 | 0.004 |
| rrf | 0.25 | 0.484 | 0.594 | 0.460 | 0.820 | 0.166 | 0/50 | 11/10/29 | 0.006 |
| rrf | 0.5 | 0.483 | 0.598 | 0.460 | 0.820 | 0.162 | 0/50 | 10/11/29 | 0.003 |
| rrf | 0.75 | 0.503 | 0.622 | 0.500 | 0.840 | 0.170 | 0/50 | 13/8/29 | 0.02 |
| rrf | 1 | 0.510 | 0.632 | 0.520 | 0.860 | 0.174 | 0/50 | 13/10/27 | 0.04 |
| weights | 0 | 0.563 | 0.662 | 0.560 | 0.860 | 0.192 | 3/50 | 7/17/26 | 0.001 |
| weights | 0.25 | 0.583 | 0.672 | 0.580 | 0.880 | 0.202 | 1/50 | 8/21/21 | 0.02 |
| weights | 0.5 | 0.622 | 0.694 | 0.600 | 0.900 | 0.218 | 1/50 | – | – |
| weights | 0.75 | 0.638 | 0.719 | 0.620 | 0.920 | 0.222 | 1/50 | 15/25/10 | 0.42 |
| weights | 1 | 0.636 | 0.709 | 0.600 | 0.920 | 0.228 | 2/50 | 14/20/16 | 0.86 |

## Rank fusion over chosen paths

Each row fuses only the paths it names (segmenter jieba); W/T/L and p compare it with the configured weights, as above.

| paths | unit_share | NDCG@10 | MRR | Hit@1 | Hit@10 | P@10 | W/T/L | p |
|---|---|---|---|---|---|---|---|---|
| file_name+file_path | – | 0.158 | 0.241 | 0.180 | 0.340 | 0.050 | 2/5/43 | < 0.001 |
| file_name+file_path+fts | 0 | 0.356 | 0.479 | 0.380 | 0.680 | 0.120 | 5/7/38 | < 0.001 |
| file_name+file_path+fts | 0.25 | 0.371 | 0.494 | 0.400 | 0.700 | 0.122 | 5/7/38 | < 0.001 |
| file_name+file_path+fts | 0.5 | 0.376 | 0.510 | 0.400 | 0.700 | 0.120 | 6/7/37 | < 0.001 |
| file_name+file_path+fts | 0.75 | 0.376 | 0.510 | 0.400 | 0.700 | 0.122 | 8/7/35 | < 0.001 |
| file_name+file_path+fts | 1 | 0.390 | 0.517 | 0.420 | 0.740 | 0.126 | 7/8/35 | < 0.001 |
| file_name+file_path+section | 0 | 0.357 | 0.482 | 0.380 | 0.760 | 0.122 | 3/9/38 | < 0.001 |
| file_name+file_path+section | 0.25 | 0.365 | 0.487 | 0.380 | 0.760 | 0.124 | 4/9/37 | < 0.001 |
| file_name+file_path+section | 0.5 | 0.359 | 0.474 | 0.360 | 0.760 | 0.122 | 4/9/37 | < 0.001 |
| file_name+file_path+section | 0.75 | 0.359 | 0.473 | 0.360 | 0.780 | 0.122 | 4/9/37 | < 0.001 |
| file_name+file_path+section | 1 | 0.356 | 0.466 | 0.340 | 0.780 | 0.122 | 4/9/37 | < 0.001 |
| file_name+fts | 0 | 0.409 | 0.572 | 0.480 | 0.720 | 0.130 | 5/7/38 | < 0.001 |
| file_name+fts | 0.25 | 0.417 | 0.570 | 0.480 | 0.740 | 0.132 | 6/7/37 | < 0.001 |
| file_name+fts | 0.5 | 0.420 | 0.580 | 0.480 | 0.740 | 0.132 | 6/7/37 | < 0.001 |
| file_name+fts | 0.75 | 0.421 | 0.588 | 0.500 | 0.720 | 0.130 | 8/7/35 | < 0.001 |
| file_name+fts | 1 | 0.436 | 0.594 | 0.500 | 0.760 | 0.132 | 8/8/34 | < 0.001 |
| file_name+section | 0 | 0.405 | 0.569 | 0.460 | 0.800 | 0.128 | 6/8/36 | < 0.001 |
| file_name+section | 0.25 | 0.411 | 0.570 | 0.460 | 0.820 | 0.132 | 7/8/35 | < 0.001 |
| file_name+section | 0.5 | 0.413 | 0.570 | 0.460 | 0.820 | 0.130 | 7/7/36 | < 0.001 |
| file_name+section | 0.75 | 0.411 | 0.570 | 0.460 | 0.800 | 0.128 | 7/8/35 | < 0.001 |
| file_name+section | 1 | 0.401 | 0.561 | 0.440 | 0.800 | 0.124 | 6/8/36 | < 0.001 |
| file_name+section+fts | 0 | 0.531 | 0.653 | 0.560 | 0.900 | 0.186 | 13/9/28 | 0.03 |
| file_name+section+fts | 0.25 | 0.543 | 0.660 | 0.560 | 0.880 | 0.188 | 13/10/27 | 0.04 |
| file_name+section+fts | 0.5 | 0.558 | 0.672 | 0.560 | 0.900 | 0.194 | 14/10/26 | 0.08 |
| file_name+section+fts | 0.75 | 0.573 | 0.698 | 0.600 | 0.900 | 0.198 | 15/9/26 | 0.12 |
| file_name+section+fts | 1 | 0.575 | 0.700 | 0.600 | 0.940 | 0.202 | 15/10/25 | 0.15 |
| file_path+fts | 0 | 0.270 | 0.353 | 0.220 | 0.560 | 0.100 | 3/6/41 | < 0.001 |
| file_path+fts | 0.25 | 0.306 | 0.388 | 0.280 | 0.620 | 0.112 | 5/6/39 | < 0.001 |
| file_path+fts | 0.5 | 0.317 | 0.397 | 0.260 | 0.640 | 0.116 | 5/6/39 | < 0.001 |
| file_path+fts | 0.75 | 0.318 | 0.391 | 0.240 | 0.660 | 0.120 | 6/7/37 | < 0.001 |
| file_path+fts | 1 | 0.318 | 0.405 | 0.280 | 0.640 | 0.114 | 6/7/37 | < 0.001 |
| file_path+section | 0 | 0.368 | 0.500 | 0.400 | 0.660 | 0.116 | 6/9/35 | < 0.001 |
| file_path+section | 0.25 | 0.383 | 0.514 | 0.420 | 0.660 | 0.120 | 7/9/34 | < 0.001 |
| file_path+section | 0.5 | 0.384 | 0.518 | 0.440 | 0.660 | 0.118 | 7/9/34 | < 0.001 |
| file_path+section | 0.75 | 0.376 | 0.514 | 0.440 | 0.660 | 0.114 | 6/8/36 | < 0.001 |
| file_path+section | 1 | 0.384 | 0.512 | 0.420 | 0.700 | 0.120 | 5/8/37 | < 0.001 |
| file_path+section+fts | 0 | 0.465 | 0.520 | 0.380 | 0.840 | 0.176 | 9/8/33 | < 0.001 |
| file_path+section+fts | 0.25 | 0.481 | 0.531 | 0.400 | 0.820 | 0.182 | 11/8/31 | 0.003 |
| file_path+section+fts | 0.5 | 0.498 | 0.565 | 0.420 | 0.840 | 0.186 | 15/8/27 | 0.09 |
| file_path+section+fts | 0.75 | 0.517 | 0.586 | 0.440 | 0.880 | 0.196 | 17/9/24 | 0.35 |
| file_path+section+fts | 1 | 0.532 | 0.616 | 0.480 | 0.900 | 0.198 | 18/9/23 | 0.53 |
| section+fts | 0 | 0.498 | 0.606 | 0.480 | 0.840 | 0.176 | 7/10/33 | < 0.001 |
| section+fts | 0.25 | 0.499 | 0.607 | 0.460 | 0.820 | 0.174 | 9/9/32 | < 0.001 |
| section+fts | 0.5 | 0.532 | 0.653 | 0.500 | 0.820 | 0.180 | 14/10/26 | 0.08 |
| section+fts | 0.75 | 0.567 | 0.679 | 0.540 | 0.900 | 0.192 | 17/12/21 | 0.63 |
| section+fts | 1 | 0.588 | 0.705 | 0.560 | 0.920 | 0.200 | 18/10/22 | 0.64 |

Best on this half: section+fts at unit_share 1 (highest mean NDCG@10; a tie goes to fewer paths, then the lower unit_share).

## NDCG@10 by question type (unit_share 0.5)

| system | howto (10) | identifier (10) | paraphrase (10) | term (10) | troubleshoot (10) |
|---|---|---|---|---|---|
| file_name | 0.152 | 0.361 | 0.030 | 0.285 | 0.180 |
| file_path | 0.000 | 0.179 | 0.048 | 0.028 | 0.106 |
| section | 0.600 | 0.631 | 0.266 | 0.663 | 0.480 |
| fts | 0.546 | 0.622 | 0.219 | 0.469 | 0.251 |
| rrf | 0.512 | 0.562 | 0.256 | 0.713 | 0.372 |
| weights | 0.729 | 0.777 | 0.275 | 0.771 | 0.556 |

## Best unit_share on this half

Highest mean NDCG@10; a tie goes to the configured value.

- section: 0.25
- fts: 0.75
- rrf: 1
- weights: 0.75
