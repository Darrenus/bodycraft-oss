# Published reports re-run after the tie-breaking fix

Until the fix, a file's best-unit rate (`_best_unit` in `retrieve.py`) added up term
weights in the order a Python set yields them. That order depends on the per-process
string hashing, and floating-point addition depends on order, so files that should tie
could come out a last bit apart and be ordered by that bit instead of by path. The sum is
now exact (`math.fsum`); `test_best_unit_rate_does_not_depend_on_string_hashing` runs it
under 16 hash seeds.

Every report in this directory was re-run with the fix, using the command it was made
with: the same labels, split, half, `unit_share` values and segmenters, and for
`tuning-baseline.md` and `heldout.md` the configuration of that time (fingerprint
`7060ff9830225f12`, recovered from commit `90dc0f7`). The table lists every number that
changed. Report formats have changed since some of these were made (a p column, a line
counting confirmed questions outside the split); those differences are not listed.

These changes come from the order dependence alone. Retrieval code has not changed since
the reports were made, apart from the jieba segmenter, which the first-round reports did not
use, and the index file predates them all. And the old code, run again under many hash seeds
(12 to 60 per report), gives back every published value in the table below under some seed:
one seed reproduces `tuning-baseline.md` and `tuning-segmenter.md` in full, and the affected
rows of `tuning-2.md` and `heldout-2.md`; for `heldout.md` each value turns up under some
seed, though no single seed of 60 gives all of them at once. Each published report is one of
the outcomes the old code could give.

Reports with no changed number: `heldout-segmenter.md`, `heldout-2-new.md`,
`tuning-fusion.md`, `heldout-fusion.md`.

Nothing here changes a setting or a finding. The configured weights at `unit_share` 0.5
come out the same in every report. Of the comparisons fixed before each held-out run,
only one number moves: the MRR of four-path rank fusion at `unit_share` 1 in
`heldout-2.md`, 0.572 to 0.573 (its NDCG@10, W/T/L and p stay the same). The published
reports are left as they were run, since they are the record of what was seen.

| report | table | row | column | published | after the fix |
|---|---|---|---|---|---|
| `tuning-baseline.md` | main table | rrf 1 | MRR | 0.525 | 0.526 |
| `tuning-baseline.md` | main table | weights 0.25 | MRR | 0.637 | 0.638 |
| `tuning-baseline.md` | main table | weights 1 | MRR | 0.639 | 0.640 |
| `tuning-baseline.md` | Per question | q28 | fts | 126 | 114 |
| `tuning-baseline.md` | Per question | q28 | rrf | 49 | 46 |
| `heldout.md` | main table | fts 0.5 | NDCG@10 | 0.484 | 0.491 |
| `heldout.md` | main table | fts 0.5 | MRR | 0.573 | 0.599 |
| `heldout.md` | main table | fts 0.5 | Hit@1 | 0.421 | 0.474 |
| `heldout.md` | main table | fts 1 | NDCG@10 | 0.469 | 0.480 |
| `heldout.md` | main table | fts 1 | P@10 | 0.189 | 0.195 |
| `heldout.md` | main table | rrf 1 | NDCG@10 | 0.577 | 0.584 |
| `heldout.md` | main table | rrf 1 | MRR | 0.633 | 0.634 |
| `heldout.md` | main table | rrf 1 | W/T/L | 8/2/9 | 8/3/8 |
| `heldout.md` | main table | weights 1 | NDCG@10 | 0.640 | 0.634 |
| `heldout.md` | main table | weights 1 | P@10 | 0.232 | 0.226 |
| `heldout.md` | NDCG@10 by question type | fts | howto (7) | 0.439 | 0.460 |
| `heldout.md` | Per question | q02 | fts | 2 | 1 |
| `tuning-segmenter.md` | Per question | q28 | fts (bigram) | 122 | 114 |
| `tuning-segmenter.md` | Per question | q28 | rrf (bigram) | 48 | 46 |
| `tuning-2.md` | main table | weights 1 bigram | MRR | 0.624 | 0.625 |
| `tuning-2.md` | Per question | q28 | rrf (bigram) | 45 | 46 |
| `heldout-2.md` | main table | fts 0.5 bigram | NDCG@10 | 0.478 | 0.479 |
| `heldout-2.md` | main table | fts 1 jieba | NDCG@10 | 0.479 | 0.480 |
| `heldout-2.md` | main table | fts 1 jieba | MRR | 0.588 | 0.589 |
| `heldout-2.md` | main table | fts 1 jieba | Hit@10 | 0.837 | 0.857 |
| `heldout-2.md` | main table | fts 1 jieba | P@10 | 0.178 | 0.180 |
| `heldout-2.md` | main table | fts 1 jieba | W/T/L | 11/6/32 | 12/5/32 |
| `heldout-2.md` | main table | fts 1 bigram | NDCG@10 | 0.496 | 0.497 |
| `heldout-2.md` | main table | rrf 1 jieba | MRR | 0.572 | 0.573 |
| `heldout-2.md` | main table | weights 1 bigram | NDCG@10 | 0.592 | 0.590 |
| `heldout-2.md` | main table | weights 1 bigram | P@10 | 0.198 | 0.196 |
| `heldout-2.md` | Segmenters compared | fts | NDCG@10 bigram | 0.478 | 0.479 |
