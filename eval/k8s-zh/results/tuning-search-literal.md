# Weight search: literal paths, tuning half

- date: 2026-12-08
- labels: `eval/k8s-zh/questions.md`, digest `32160490d331d99a`; 50 questions (tuning half of `eval/k8s-zh/split-2.json`)
- index: `data/k8s-zh.db`; base weights: `config/strategy_weights.json`, digest `68304e49e44b5c6d`, segmenter jieba
- searched: the weights of file_name, file_path, section, fts in each of the profiles balanced, multi, precise, semantic (each profile sums to 6; other paths 0), and unit_share from 0, 0.25, 0.5, 0.75, 1
- per seed: 400 random settings, then 40 generations of 40 (elites 2, tournament 3); seeds 1, 2, 3, 4, 5; 5-fold cross-validation, fold seed 1

## On all questions of the half

Mean NDCG@10 of the best setting each seed found. These are the questions the weights were picked on, so they flatter the search; see the cross-validated estimate below.

| seed | after the random stage | best | unit_share | settings scored | weights file |
|---|---|---|---|---|---|
| 1 | 0.647 | 0.665 | 0.75 | 1900 | `eval/k8s-zh/search/literal-seed1.json` |
| 2 (chosen) | 0.651 | 0.668 | 0.75 | 1892 | `eval/k8s-zh/search/literal-seed2.json` |
| 3 | 0.649 | 0.668 | 0.75 | 1904 | `eval/k8s-zh/search/literal-seed3.json` |
| 4 | 0.649 | 0.664 | 0.75 | 1893 | `eval/k8s-zh/search/literal-seed4.json` |
| 5 | 0.646 | 0.667 | 0.75 | 1902 | `eval/k8s-zh/search/literal-seed5.json` |

Across seeds: mean 0.666, standard deviation 0.002, range 0.664 to 0.668. The configured weights score 0.622 on the same questions.

Weights of the chosen setting, and the range of each weight across the seeds' best settings:

| profile | file_name | file_path | section | fts |
|---|---|---|---|---|
| balanced | 1.064 (1.06–2.62) | 2.047 (0.09–2.05) | 1.961 (1.65–2.84) | 0.928 (0.32–1.38) |
| multi | 1.320 (1.07–2.15) | 2.003 (0.05–2.00) | 1.377 (1.38–2.78) | 1.300 (0.40–1.39) |
| precise | 2.236 (1.72–2.50) | 0.325 (0.05–1.51) | 2.500 (1.73–2.51) | 0.939 (0.65–1.47) |
| semantic | 2.230 (0.63–2.23) | 0.715 (0.71–3.22) | 2.269 (0.74–2.33) | 0.786 (0.76–1.41) |

## Cross-validated estimate

Each fold's questions are scored with the weights the whole search (every seed) picked on the other folds, so no question is scored by weights that saw it. W/T/L counts questions on which the out-of-fold weights scored a higher, equal or lower NDCG@10.

| fold | questions | best on the other folds | unit_share | NDCG@10 on the fold |
|---|---|---|---|---|
| 1 | q22, q23, q24, q28, q29, q44, q56, q75, q77, q100 | 0.679 (seed 2) | 0.75 | 0.615 |
| 2 | q03, q08, q11, q27, q30, q35, q40, q47, q49, q96 | 0.674 (seed 2) | 0.75 | 0.631 |
| 3 | q04, q10, q15, q55, q57, q65, q67, q73, q83, q84 | 0.648 (seed 1) | 0.75 | 0.728 |
| 4 | q01, q41, q50, q74, q76, q80, q92, q94, q95, q99 | 0.675 (seed 3) | 0.75 | 0.609 |
| 5 | q16, q20, q33, q39, q53, q58, q69, q70, q82, q86 | 0.684 (seed 1) | 0.75 | 0.564 |

| out-of-fold weights against | its NDCG@10 | out-of-fold NDCG@10 | W/T/L | p |
|---|---|---|---|---|
| configured weights | 0.622 | 0.629 | 17/18/15 | 0.86 |
| rrf:section+fts@1 | 0.588 | 0.629 | 22/11/17 | 0.52 |

In-sample best 0.668 against out-of-fold 0.629: the difference is what picking the best of many settings on these questions adds by itself.

Chosen: seed 2, written to `eval/k8s-zh/search/literal-best.json`.
