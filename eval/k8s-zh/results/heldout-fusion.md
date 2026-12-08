# Evaluation: heldout half

- date: 2026-12-08
- labels: `eval/k8s-zh/questions.md`, digest `32160490d331d99a`; 49 questions in this half
- split: `eval/k8s-zh/split-2.json`, seed 20261207; extends `split.json` (digest `b4cad2cf01d023e5`)
- index: `data/k8s-zh.db`, 1697 files
- weights: `config/strategy_weights.json`, digest `68304e49e44b5c6d`; configured unit_share 0.5, segmenter jieba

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
| rrf | 0.5 | 0.492 | 0.542 | 0.388 | 0.816 | 0.188 | 0/49 | 7/12/30 | < 0.001 |
| rrf | 1 | 0.502 | 0.573 | 0.429 | 0.796 | 0.186 | 0/49 | 7/12/30 | < 0.001 |
| weights | 0.5 | 0.606 | 0.688 | 0.571 | 0.898 | 0.212 | 1/49 | – | – |
| weights | 1 | 0.609 | 0.683 | 0.571 | 0.918 | 0.216 | 3/49 | 15/23/11 | 0.56 |

## Rank fusion over chosen paths

Each row fuses only the paths it names (segmenter jieba); W/T/L and p compare it with the configured weights, as above.

| paths | unit_share | NDCG@10 | MRR | Hit@1 | Hit@10 | P@10 | W/T/L | p |
|---|---|---|---|---|---|---|---|---|
| section+fts | 0.5 | 0.548 | 0.617 | 0.490 | 0.878 | 0.196 | 11/11/27 | 0.01 |
| section+fts | 1 | 0.585 | 0.681 | 0.571 | 0.878 | 0.200 | 17/10/22 | 0.52 |

## NDCG@10 by question type (unit_share 0.5)

| system | howto (10) | identifier (10) | paraphrase (10) | term (10) | troubleshoot (9) |
|---|---|---|---|---|---|
| file_name | 0.125 | 0.175 | 0.069 | 0.334 | 0.087 |
| file_path | 0.049 | 0.066 | 0.028 | 0.000 | 0.000 |
| section | 0.539 | 0.564 | 0.200 | 0.757 | 0.423 |
| fts | 0.312 | 0.708 | 0.426 | 0.456 | 0.332 |
| rrf | 0.404 | 0.611 | 0.294 | 0.733 | 0.413 |
| weights | 0.514 | 0.760 | 0.452 | 0.777 | 0.519 |
