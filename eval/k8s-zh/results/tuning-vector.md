# Evaluation: tuning half

- date: 2026-12-08
- labels: `eval/k8s-zh/questions.md`, digest `32160490d331d99a`; 50 questions in this half
- split: `eval/k8s-zh/split-2.json`, seed 20261207; extends `split.json` (digest `b4cad2cf01d023e5`)
- index: `data/k8s-zh.db`, 1697 files
- weights: `config/strategy_weights.json`, digest `68304e49e44b5c6d`; configured unit_share 0.5, segmenter jieba
- vectors: `BAAI/bge-small-zh-v1.5@7999e1d3359715c523056ef9478215996d62a620`, 17574 chunks, top 100 files per question; question form instruction (also run: plain)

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
| vector | – | 0.582 | 0.713 | 0.600 | 0.900 | 0.198 | 0/50 | 21/8/21 | 1.00 |
| vector:plain | – | 0.553 | 0.683 | 0.580 | 0.900 | 0.192 | 0/50 | 20/7/23 | 0.76 |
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
| weights+vector | 0 | 0.628 | 0.763 | 0.640 | 0.920 | 0.210 | 0/50 | 22/9/19 | 0.76 |
| weights+vector | 0.25 | 0.630 | 0.763 | 0.640 | 0.920 | 0.212 | 0/50 | 22/10/18 | 0.64 |
| weights+vector | 0.5 | 0.632 | 0.766 | 0.660 | 0.920 | 0.212 | 0/50 | 21/10/19 | 0.87 |
| weights+vector | 0.75 | 0.634 | 0.766 | 0.660 | 0.920 | 0.214 | 0/50 | 21/10/19 | 0.87 |
| weights+vector | 1 | 0.630 | 0.757 | 0.640 | 0.920 | 0.216 | 0/50 | 21/9/20 | 1.00 |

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
| file_name+file_path+fts+vector | 0 | 0.503 | 0.607 | 0.480 | 0.820 | 0.192 | 12/9/29 | 0.01 |
| file_name+file_path+fts+vector | 0.25 | 0.518 | 0.608 | 0.480 | 0.840 | 0.200 | 13/8/29 | 0.02 |
| file_name+file_path+fts+vector | 0.5 | 0.512 | 0.607 | 0.480 | 0.800 | 0.192 | 13/8/29 | 0.02 |
| file_name+file_path+fts+vector | 0.75 | 0.520 | 0.618 | 0.500 | 0.800 | 0.194 | 14/8/28 | 0.04 |
| file_name+file_path+fts+vector | 1 | 0.519 | 0.619 | 0.500 | 0.860 | 0.190 | 15/7/28 | 0.07 |
| file_name+file_path+section | 0 | 0.357 | 0.482 | 0.380 | 0.760 | 0.122 | 3/9/38 | < 0.001 |
| file_name+file_path+section | 0.25 | 0.365 | 0.487 | 0.380 | 0.760 | 0.124 | 4/9/37 | < 0.001 |
| file_name+file_path+section | 0.5 | 0.359 | 0.474 | 0.360 | 0.760 | 0.122 | 4/9/37 | < 0.001 |
| file_name+file_path+section | 0.75 | 0.359 | 0.473 | 0.360 | 0.780 | 0.122 | 4/9/37 | < 0.001 |
| file_name+file_path+section | 1 | 0.356 | 0.466 | 0.340 | 0.780 | 0.122 | 4/9/37 | < 0.001 |
| file_name+file_path+section+fts+vector | 0 | 0.597 | 0.710 | 0.620 | 0.900 | 0.212 | 20/10/20 | 1.00 |
| file_name+file_path+section+fts+vector | 0.25 | 0.604 | 0.735 | 0.640 | 0.900 | 0.212 | 20/10/20 | 1.00 |
| file_name+file_path+section+fts+vector | 0.5 | 0.616 | 0.740 | 0.660 | 0.900 | 0.214 | 20/12/18 | 0.87 |
| file_name+file_path+section+fts+vector | 0.75 | 0.614 | 0.722 | 0.620 | 0.920 | 0.212 | 19/12/19 | 1.00 |
| file_name+file_path+section+fts+vector | 1 | 0.623 | 0.741 | 0.640 | 0.920 | 0.212 | 22/10/18 | 0.64 |
| file_name+file_path+section+vector | 0 | 0.524 | 0.667 | 0.540 | 0.920 | 0.172 | 19/8/23 | 0.64 |
| file_name+file_path+section+vector | 0.25 | 0.536 | 0.678 | 0.560 | 0.920 | 0.174 | 19/8/23 | 0.64 |
| file_name+file_path+section+vector | 0.5 | 0.534 | 0.673 | 0.560 | 0.920 | 0.174 | 19/8/23 | 0.64 |
| file_name+file_path+section+vector | 0.75 | 0.536 | 0.663 | 0.540 | 0.920 | 0.178 | 19/8/23 | 0.64 |
| file_name+file_path+section+vector | 1 | 0.533 | 0.658 | 0.520 | 0.900 | 0.174 | 18/8/24 | 0.44 |
| file_name+file_path+vector | – | 0.421 | 0.546 | 0.440 | 0.800 | 0.140 | 11/8/31 | 0.003 |
| file_name+fts | 0 | 0.409 | 0.572 | 0.480 | 0.720 | 0.130 | 5/7/38 | < 0.001 |
| file_name+fts | 0.25 | 0.417 | 0.570 | 0.480 | 0.740 | 0.132 | 6/7/37 | < 0.001 |
| file_name+fts | 0.5 | 0.420 | 0.580 | 0.480 | 0.740 | 0.132 | 6/7/37 | < 0.001 |
| file_name+fts | 0.75 | 0.421 | 0.588 | 0.500 | 0.720 | 0.130 | 8/7/35 | < 0.001 |
| file_name+fts | 1 | 0.436 | 0.594 | 0.500 | 0.760 | 0.132 | 8/8/34 | < 0.001 |
| file_name+fts+vector | 0 | 0.550 | 0.673 | 0.580 | 0.900 | 0.202 | 13/9/28 | 0.03 |
| file_name+fts+vector | 0.25 | 0.576 | 0.696 | 0.600 | 0.900 | 0.208 | 15/7/28 | 0.07 |
| file_name+fts+vector | 0.5 | 0.576 | 0.685 | 0.580 | 0.880 | 0.206 | 14/8/28 | 0.04 |
| file_name+fts+vector | 0.75 | 0.583 | 0.685 | 0.560 | 0.880 | 0.208 | 15/8/27 | 0.09 |
| file_name+fts+vector | 1 | 0.584 | 0.698 | 0.580 | 0.920 | 0.204 | 16/8/26 | 0.16 |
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
| file_name+section+fts+vector | 0 | 0.627 | 0.744 | 0.640 | 0.940 | 0.216 | 22/9/19 | 0.76 |
| file_name+section+fts+vector | 0.25 | 0.633 | 0.761 | 0.660 | 0.940 | 0.216 | 21/9/20 | 1.00 |
| file_name+section+fts+vector | 0.5 | 0.639 | 0.788 | 0.720 | 0.920 | 0.210 | 20/10/20 | 1.00 |
| file_name+section+fts+vector | 0.75 | 0.650 | 0.787 | 0.700 | 0.920 | 0.214 | 22/10/18 | 0.64 |
| file_name+section+fts+vector | 1 | 0.650 | 0.789 | 0.700 | 0.940 | 0.214 | 23/10/17 | 0.43 |
| file_name+section+vector | 0 | 0.572 | 0.752 | 0.660 | 0.920 | 0.182 | 19/8/23 | 0.64 |
| file_name+section+vector | 0.25 | 0.582 | 0.749 | 0.660 | 0.920 | 0.188 | 19/8/23 | 0.64 |
| file_name+section+vector | 0.5 | 0.575 | 0.739 | 0.660 | 0.900 | 0.186 | 19/8/23 | 0.64 |
| file_name+section+vector | 0.75 | 0.573 | 0.722 | 0.640 | 0.900 | 0.188 | 19/8/23 | 0.64 |
| file_name+section+vector | 1 | 0.564 | 0.709 | 0.620 | 0.900 | 0.184 | 19/8/23 | 0.64 |
| file_name+vector | – | 0.472 | 0.630 | 0.520 | 0.860 | 0.154 | 13/9/28 | 0.03 |
| file_path+fts | 0 | 0.270 | 0.353 | 0.220 | 0.560 | 0.100 | 3/6/41 | < 0.001 |
| file_path+fts | 0.25 | 0.306 | 0.388 | 0.280 | 0.620 | 0.112 | 5/6/39 | < 0.001 |
| file_path+fts | 0.5 | 0.317 | 0.397 | 0.260 | 0.640 | 0.116 | 5/6/39 | < 0.001 |
| file_path+fts | 0.75 | 0.318 | 0.391 | 0.240 | 0.660 | 0.120 | 6/7/37 | < 0.001 |
| file_path+fts | 1 | 0.318 | 0.405 | 0.280 | 0.640 | 0.114 | 6/7/37 | < 0.001 |
| file_path+fts+vector | 0 | 0.484 | 0.584 | 0.480 | 0.880 | 0.186 | 13/8/29 | 0.02 |
| file_path+fts+vector | 0.25 | 0.501 | 0.561 | 0.420 | 0.860 | 0.192 | 14/9/27 | 0.06 |
| file_path+fts+vector | 0.5 | 0.505 | 0.556 | 0.400 | 0.840 | 0.192 | 17/8/25 | 0.28 |
| file_path+fts+vector | 0.75 | 0.513 | 0.569 | 0.420 | 0.840 | 0.190 | 19/8/23 | 0.64 |
| file_path+fts+vector | 1 | 0.521 | 0.580 | 0.440 | 0.880 | 0.192 | 18/7/25 | 0.36 |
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
| file_path+section+fts+vector | 0 | 0.572 | 0.659 | 0.520 | 0.900 | 0.206 | 22/7/21 | 1.00 |
| file_path+section+fts+vector | 0.25 | 0.586 | 0.679 | 0.540 | 0.900 | 0.208 | 21/8/21 | 1.00 |
| file_path+section+fts+vector | 0.5 | 0.603 | 0.709 | 0.600 | 0.900 | 0.208 | 20/11/19 | 1.00 |
| file_path+section+fts+vector | 0.75 | 0.604 | 0.685 | 0.560 | 0.920 | 0.214 | 21/9/20 | 1.00 |
| file_path+section+fts+vector | 1 | 0.617 | 0.709 | 0.580 | 0.920 | 0.214 | 22/9/19 | 0.76 |
| file_path+section+vector | 0 | 0.555 | 0.668 | 0.580 | 0.920 | 0.192 | 21/7/22 | 1.00 |
| file_path+section+vector | 0.25 | 0.563 | 0.662 | 0.560 | 0.920 | 0.196 | 20/7/23 | 0.76 |
| file_path+section+vector | 0.5 | 0.558 | 0.656 | 0.560 | 0.940 | 0.198 | 19/7/24 | 0.54 |
| file_path+section+vector | 0.75 | 0.552 | 0.641 | 0.540 | 0.920 | 0.196 | 19/7/24 | 0.54 |
| file_path+section+vector | 1 | 0.553 | 0.635 | 0.520 | 0.920 | 0.198 | 19/7/24 | 0.54 |
| file_path+vector | – | 0.410 | 0.527 | 0.440 | 0.720 | 0.140 | 14/8/28 | 0.04 |
| fts+vector | 0 | 0.549 | 0.643 | 0.500 | 0.860 | 0.208 | 14/8/28 | 0.04 |
| fts+vector | 0.25 | 0.572 | 0.677 | 0.540 | 0.860 | 0.208 | 15/9/26 | 0.12 |
| fts+vector | 0.5 | 0.580 | 0.673 | 0.520 | 0.840 | 0.204 | 17/10/23 | 0.43 |
| fts+vector | 0.75 | 0.604 | 0.688 | 0.540 | 0.880 | 0.216 | 17/11/22 | 0.52 |
| fts+vector | 1 | 0.609 | 0.702 | 0.560 | 0.940 | 0.212 | 17/9/24 | 0.35 |
| section+fts | 0 | 0.498 | 0.606 | 0.480 | 0.840 | 0.176 | 7/10/33 | < 0.001 |
| section+fts | 0.25 | 0.499 | 0.607 | 0.460 | 0.820 | 0.174 | 9/9/32 | < 0.001 |
| section+fts | 0.5 | 0.532 | 0.653 | 0.500 | 0.820 | 0.180 | 14/10/26 | 0.08 |
| section+fts | 0.75 | 0.567 | 0.679 | 0.540 | 0.900 | 0.192 | 17/12/21 | 0.63 |
| section+fts | 1 | 0.588 | 0.705 | 0.560 | 0.920 | 0.200 | 18/10/22 | 0.64 |
| section+fts+vector | 0 | 0.613 | 0.735 | 0.620 | 0.940 | 0.214 | 22/8/20 | 0.88 |
| section+fts+vector | 0.25 | 0.622 | 0.753 | 0.640 | 0.940 | 0.214 | 23/9/18 | 0.53 |
| section+fts+vector | 0.5 | 0.647 | 0.789 | 0.720 | 0.920 | 0.220 | 24/12/14 | 0.14 |
| section+fts+vector | 0.75 | 0.650 | 0.770 | 0.680 | 0.940 | 0.224 | 25/11/14 | 0.11 |
| section+fts+vector | 1 | 0.668 | 0.805 | 0.720 | 0.940 | 0.224 | 27/10/13 | 0.04 |
| section+vector | 0 | 0.633 | 0.778 | 0.680 | 0.960 | 0.206 | 22/10/18 | 0.64 |
| section+vector | 0.25 | 0.635 | 0.773 | 0.680 | 0.960 | 0.206 | 22/10/18 | 0.64 |
| section+vector | 0.5 | 0.626 | 0.756 | 0.660 | 0.940 | 0.204 | 20/10/20 | 1.00 |
| section+vector | 0.75 | 0.620 | 0.724 | 0.600 | 0.940 | 0.210 | 20/9/21 | 1.00 |
| section+vector | 1 | 0.620 | 0.720 | 0.600 | 0.940 | 0.206 | 20/8/22 | 0.88 |

Best on this half: section+fts+vector at unit_share 1 (highest mean NDCG@10; a tie goes to fewer paths, then the lower unit_share).

## Pairs compared

Each row compares two systems named before the run (segmenter jieba): W/T/L counts the questions on which the first scored a higher, equal or lower NDCG@10 than the second.

| first | second | NDCG@10 first | NDCG@10 second | W/T/L | p |
|---|---|---|---|---|---|
| vector:plain | vector | 0.553 | 0.582 | 8/21/21 | 0.02 |
| weights+vector u=0.5 | weights u=0.5 | 0.632 | 0.622 | 21/10/19 | 0.87 |

## NDCG@10 by question type (unit_share 0.5)

| system | howto (10) | identifier (10) | paraphrase (10) | term (10) | troubleshoot (10) |
|---|---|---|---|---|---|
| file_name | 0.152 | 0.361 | 0.030 | 0.285 | 0.180 |
| file_path | 0.000 | 0.179 | 0.048 | 0.028 | 0.106 |
| section | 0.600 | 0.631 | 0.266 | 0.663 | 0.480 |
| fts | 0.546 | 0.622 | 0.219 | 0.469 | 0.251 |
| vector | 0.547 | 0.670 | 0.340 | 0.754 | 0.598 |
| vector:plain | 0.507 | 0.636 | 0.292 | 0.759 | 0.570 |
| rrf | 0.512 | 0.562 | 0.256 | 0.713 | 0.372 |
| weights | 0.729 | 0.777 | 0.275 | 0.771 | 0.556 |
| weights+vector | 0.656 | 0.744 | 0.347 | 0.804 | 0.611 |

## Best unit_share on this half

Highest mean NDCG@10; a tie goes to the configured value.

- section: 0.25
- fts: 0.75
- rrf: 1
- weights: 0.75
- weights+vector: 0.75
