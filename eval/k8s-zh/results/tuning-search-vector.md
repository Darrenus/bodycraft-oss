# Weight search: vector paths, tuning half

- date: 2026-12-08
- labels: `eval/k8s-zh/questions.md`, digest `32160490d331d99a`; 50 questions (tuning half of `eval/k8s-zh/split-2.json`)
- index: `data/k8s-zh.db`; base weights: `config/strategy_weights.json`, digest `68304e49e44b5c6d`, segmenter jieba
- vectors: `BAAI/bge-small-zh-v1.5@7999e1d3359715c523056ef9478215996d62a620`, question form instruction
- searched: the weights of file_name, file_path, section, fts, vector in each of the profiles balanced, multi, precise, semantic (each profile sums to 6; other paths 0), and unit_share from 0, 0.25, 0.5, 0.75, 1
- per seed: 400 random settings, then 40 generations of 40 (elites 2, tournament 3); seeds 1, 2, 3, 4, 5; 5-fold cross-validation, fold seed 1

## On all questions of the half

Mean NDCG@10 of the best setting each seed found. These are the questions the weights were picked on, so they flatter the search; see the cross-validated estimate below.

| seed | after the random stage | best | unit_share | settings scored | weights file |
|---|---|---|---|---|---|
| 1 | 0.700 | 0.722 | 1 | 1893 | `eval/k8s-zh/search/vector-seed1.json` |
| 2 (chosen) | 0.698 | 0.724 | 0.75 | 1902 | `eval/k8s-zh/search/vector-seed2.json` |
| 3 | 0.693 | 0.718 | 0.75 | 1900 | `eval/k8s-zh/search/vector-seed3.json` |
| 4 | 0.692 | 0.720 | 0.5 | 1906 | `eval/k8s-zh/search/vector-seed4.json` |
| 5 | 0.700 | 0.719 | 0.5 | 1899 | `eval/k8s-zh/search/vector-seed5.json` |

Across seeds: mean 0.721, standard deviation 0.002, range 0.718 to 0.724. The configured weights score 0.622 on the same questions.

Weights of the chosen setting, and the range of each weight across the seeds' best settings:

| profile | file_name | file_path | section | fts | vector |
|---|---|---|---|---|---|
| balanced | 2.345 (0.46–3.20) | 0.852 (0.06–2.07) | 2.374 (1.14–2.37) | 0.429 (0.04–1.49) | 0.000 (0.00–1.02) |
| multi | 2.130 (0.82–2.20) | 0.351 (0.07–2.13) | 2.032 (1.61–2.10) | 0.997 (0.57–1.15) | 0.490 (0.43–0.82) |
| precise | 0.851 (0.85–3.60) | 2.644 (0.48–2.64) | 0.804 (0.42–1.55) | 1.284 (0.00–1.28) | 0.417 (0.00–0.70) |
| semantic | 2.894 (0.19–2.89) | 1.634 (0.42–2.16) | 0.922 (0.92–2.10) | 0.175 (0.12–1.51) | 0.375 (0.38–0.73) |

## Cross-validated estimate

Each fold's questions are scored with the weights the whole search (every seed) picked on the other folds, so no question is scored by weights that saw it. W/T/L counts questions on which the out-of-fold weights scored a higher, equal or lower NDCG@10.

| fold | questions | best on the other folds | unit_share | NDCG@10 on the fold |
|---|---|---|---|---|
| 1 | q22, q23, q24, q28, q29, q44, q56, q75, q77, q100 | 0.744 (seed 2) | 0.75 | 0.623 |
| 2 | q03, q08, q11, q27, q30, q35, q40, q47, q49, q96 | 0.733 (seed 3) | 0.75 | 0.634 |
| 3 | q04, q10, q15, q55, q57, q65, q67, q73, q83, q84 | 0.697 (seed 5) | 0.75 | 0.816 |
| 4 | q01, q41, q50, q74, q76, q80, q92, q94, q95, q99 | 0.718 (seed 1) | 0.25 | 0.640 |
| 5 | q16, q20, q33, q39, q53, q58, q69, q70, q82, q86 | 0.745 (seed 2) | 0.75 | 0.567 |

| out-of-fold weights against | its NDCG@10 | out-of-fold NDCG@10 | W/T/L | p |
|---|---|---|---|---|
| configured weights | 0.622 | 0.656 | 22/13/15 | 0.32 |
| rrf:section+fts+vector@1 | 0.668 | 0.656 | 19/13/18 | 1.00 |

In-sample best 0.724 against out-of-fold 0.656: the difference is what picking the best of many settings on these questions adds by itself.

Chosen: seed 2, written to `eval/k8s-zh/search/vector-best.json`.
