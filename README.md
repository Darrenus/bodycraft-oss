# bodycraft-oss

A multi-path retrieval engine for technical document corpora — and, more to the point,
a worked example of **how to stop guessing retrieval weights and start measuring them**.

Five retrieval paths run in parallel over the same corpus. Each returns a different kind
of evidence. The hard question is not how to run them; it is how much to trust each one.
This project answers that question with a search over a labelled evaluation set instead
of intuition.

> **Status.** All five retrieval paths, the four scoring strategies, the merge and an
> evaluation harness run end to end on a real corpus, from the command line.
> The vector path is evaluated and off by default: it clearly improves rank fusion, but
> added to the hand-set weights it did not pass the test built for it, on 100 fresh
> questions (45 better, 33 worse, p = 0.21), so it stays off everywhere. The weight search
> is built and run: on 50 tuning questions its gain does not survive cross-validation, so
> the hand-set weights stay; on the held-out half the searched weights beat the configured
> ones only together with the vector path, and do not clearly beat rank fusion. Ablation is
> built and run on both halves: section titles and full text carry the ranking, the file
> name and path are not shown to help on this corpus, and with the vector path off the
> four-profile merge is in practice one profile. The entity-graph path, built from the
> corpus's own glossary, is level with the hand-set weights on both halves and makes rank
> fusion worse, past the corrected threshold on the held-out half; it stays off. A fresh test
> set of 58 questions, its rules and run fixed before its pages were drawn, replicates the
> four large findings, each with p < 0.001: the vector path lifts rank fusion, the hand-set
> weights beat four-path fusion, and section titles and full text earn their place; the
> vector path added to the weights was ahead again there, as a description. A second test
> set of 100 questions, sized to test that one gap, did not confirm it; there, switching off
> the `semantic` profile, which leans hardest on the vector path, and raising `unit_share`
> to 0.75 were both ahead past p < 0.01, as descriptions to test next, not changes made.
> A third test set of 150 questions, sized to test both, confirmed neither (p = 0.13 and
> 0.14, against a threshold of 0.025), so nothing changed; the four large findings held
> there a fourth time.
> Every claim below is labelled either
> **[design]** — intended behaviour, not yet built — or **[built]** — implemented and
> covered by tests. Relevance numbers come from a question set over a public corpus, 39
> questions in the first round, 99 in the second and test sets of 58, 100 and 150 after that:
> settings are chosen on one half, the other half is run once to report them, and each test
> set checks findings and comparisons fixed before it was drawn (see
> [Evaluation](#evaluation)).

> **Where the idea comes from.** This is a from-scratch re-implementation of the retrieval
> design of BodyCraft, an internal engineering-document search system at SAIC Motor, where I
> was responsible for the five retrieval paths. The weight-search approach described below —
> weak labels from a model's file selection, a ratio objective that turned out to be gameable,
> grid search followed by a genetic algorithm, ablation — was developed and run by other
> members of that team, and its results belong to them. Nothing from the internal system is
> reused here: no code, documents, data, tuned parameters or results. The approach is listed
> below as something to reproduce on public data, and every number this README eventually
> reports will come from that public data.

## Try it

Python 3.9+ and SQLite 3.34+, plus one pure-Python package, jieba, for Chinese word
segmentation (`pip install -e .` brings it). No API key, no service.

```bash
pip install -e .                       # or prefix the commands below with PYTHONPATH=src python -m
scripts/fetch_k8s_zh.sh                # sample corpus, see below
bodycraft index data/k8s-zh/content/zh-cn/docs --db data/k8s-zh.db
bodycraft search "Deployment 滚动更新" --db data/k8s-zh.db --top 3
```

```
query    Deployment 滚动更新
terms    滚动更新 ×5.04 · 滚动 ×4.80 · Deployment ×3.06 · 更新 ×2.46
weights  68304e49e44b5c6d   499 files matched

  #  score  winner    name  path  sect   fts  file
  1   3.30  precise   0.30  0.00  1.50  1.50  concepts/workloads/controllers/deployment.md
  2   3.15  precise   0.30  0.00  1.35  1.50  tasks/run-application/update-deployment-rolling.md
  3   2.85  precise   0.00  0.00  1.35  1.50  concepts/workloads/controllers/replicationcontroller.md
```

Each column is one path's contribution (weight × match rate) under the profile that won;
the columns add up to the score. `weights` is the fingerprint of the weight file that
produced the ranking. With no query, `bodycraft search` reads one query per line, and
re-reads the weight file whenever it changes, so a weight edit shows on the next query.
Snippets are printed under each result; they are left out above.

The vector path is optional and needs a local embedding model (no API either):

```bash
pip install -e ".[vector]"             # numpy and sentence-transformers (with PyTorch, CPU is enough)
bodycraft embed --db data/k8s-zh.db    # downloads BAAI/bge-small-zh-v1.5 (about 100 MB) once
```

It stays off until a weights file sets `"vector": true`; `bodycraft eval --vector` runs it
alongside the other systems. `bodycraft embed --model hash` uses a lexical stand-in instead
of a model, which needs only numpy and says nothing about how well vectors retrieve.

On one laptop (Apple M5) indexing the 1,697 files takes about 2 seconds and a query
between 0.06 and 0.25 seconds. That is a single measurement, not a benchmark.

**Sample corpus.** The Chinese Kubernetes documentation (`content/zh-cn/docs` of
[kubernetes/website](https://github.com/kubernetes/website), CC BY 4.0, © The Kubernetes
Authors), pinned to one commit by `scripts/fetch_k8s_zh.sh`. It is Markdown with a real
heading hierarchy, Chinese prose mixed with English identifiers, and Hugo shortcodes; it is
fetched, not committed. The tests use a six-file corpus of their own in `tests/fixtures/`.

## Why five paths

A single retrieval path fails in a predictable way.

| Path | Good at | Blind to | Precision | Recall |
| --- | --- | --- | --- | --- |
| filename / path | locating a known document | anything about content | high | low |
| section title | jumping to the right subsection | prose that is not a heading | high | low |
| full-text (FTS + tokenizer) | exact terms, part numbers, values | synonyms, paraphrase | high | medium |
| dense vectors | concepts, synonyms, paraphrase | precision on rare tokens | medium | high |
| entity graph | documents linked by shared entities | anything outside the graph | high | very low |

Dense vectors are the widest net and the least precise. Section titles are the most precise
and the narrowest. Neither is sufficient on its own. The interesting engineering is in the
**merge**, and the merge is governed by weights.

## The part that matters: weights are a search problem, not a taste problem

Hand-tuned scoring weights have three problems. They encode the author's guess about which
signal is reliable. They cannot be changed safely, because nobody can tell whether a change
helped. And they are invisible, buried as magic numbers inside the scoring function.

The plan, following the approach credited above:

1. **Parameterize everything.** **[built]** Weights live in `config/strategy_weights.json`,
   one set per scoring profile. `ConfigStore` re-reads the file whenever it changes, so a
   search always uses the current weights without a restart; an invalid edit is rejected and
   the last good config stays in service. Each config has a fingerprint that is written to
   the search log, so every logged ranking can be traced to the weights that produced it.
   Auxiliary parameters are named and range-checked in code (today one: `unit_share`, see
   below). The shipped values are hand-set starting points, not tuned results.

2. **Build an evaluation set cheaply.** **[design]** The first, small set is checked by a
   person (see [Evaluation](#evaluation)) **[built]**. Relevance labels are expensive. A
   cheaper source of supervision: when a language model is asked which retrieved files to
   open, its choice is itself a relevance judgement. Files it opened are positives; files
   returned by the same search and left unopened are negatives. This is weak supervision —
   noisy, free, and biased in two known ways: the model can only choose among files that were
   already retrieved, and it tends to open whatever is ranked first. Candidates will be shown
   to the model in shuffled order, and results are reported on a small human-labelled
   held-out set. Label provenance is recorded so a weak label can never be mistaken for
   human annotation.

3. **Pick an objective that cannot be gamed.** **[built]** A ratio such as *mean score of
   selected files over mean score of all files* looks reasonable and is trivially inflated:
   push all the weight onto one path, a handful of documents score enormously, the ratio
   climbs while the ranking gets worse. **NDCG** is the objective for exactly that reason,
   with MRR, Hit@K and Precision@K reported alongside as tripwires.

4. **Search.** **[built]** A coarse search first (random or grid) to map the space, then a
   genetic algorithm over the continuous space, run several times with different seeds — the
   spread across runs is what says whether a result is a finding or noise. Weights are tuned
   on one set of queries and reported on another. On the 50 tuning questions, the gain the
   search finds does not survive cross-validation; on the held-out half, the searched
   weights do not clearly beat rank fusion; on the first fresh test set they are level with
   the hand-set weights plus the vector path, on the second ahead of them, as a
   description, and on the third level with the vector weights without `semantic` (see
   [Evaluation](#evaluation)).

5. **Ablate.** **[built]** Switch each path off and measure the loss. A path that costs
   complexity and returns nothing should be deleted, not defended; one corpus is not
   enough to show that it returns nothing. Section titles and full text earn their place
   on both halves and on all three fresh test sets; the file name and path are not shown to on this corpus; and with the
   vector path off the four-profile merge is in practice one profile (see
   [Evaluation](#evaluation)).

## Evaluation

**The question set.** [built] `eval/k8s-zh/questions.md` holds 410 questions over the
Chinese Kubernetes docs, of five kinds: the docs' own terms, task questions, paraphrases
that avoid the docs' wording, command or field names, and symptoms. Each lists the relevant
pages, graded 2 (answers it) or 1 (partial or background). A model drafted the questions
and labels without running bodycraft, and a person checked them; 407 were confirmed, and
only confirmed questions are evaluated. The reviewer accepted every drafted label in all
five batches, so the set is one checked reading of the pages, not two independent ones.

**Growing the set.** [built] 39 questions cannot tell apart gaps of a few points (see the
segmenter comparison below), so a second batch of 60 was added (q41–q100). Its topics were not picked by hand: `scripts/draw_targets.py` draws the
pages to write for at random, with a recorded seed, from fixed rules, because whoever picks
topics can lean towards what the system already finds or misses. Every page looked at is
logged with its outcome in [`eval/k8s-zh/draw-batch2.md`](eval/k8s-zh/draw-batch2.md).
Adding questions changes no earlier split, so the first-round reports below can still be
rebuilt from `split.json`. A third batch (q101–q160) was drawn and written the same way, as
a fresh test set (see *Batch 3* below and
[`draw-batch3.md`](eval/k8s-zh/draw-batch3.md)), and a fourth (q161–q260) as a test set
sized for one comparison (*Batch 4*, [`draw-batch4.md`](eval/k8s-zh/draw-batch4.md)), and
a fifth (q261–q410) as a test set sized for two (*Batch 5*,
[`draw-batch5.md`](eval/k8s-zh/draw-batch5.md)).

**The protocol.** [built] The first 39 confirmed labels were split once into a tuning half
(20) and a held-out half (19), stratified by kind, with pairs that ask the same thing in different
words kept in one half (`eval/k8s-zh/split.json`). The split records a fingerprint of the
labels, and `bodycraft eval` refuses to run once they have changed. Settings are chosen on
the tuning half; the held-out half is run after the choices are committed. Questions
confirmed later join through `bodycraft split --extend`, which keeps every question already
split in its half and deals only the new ones: re-splitting everything could move a
question that settings were chosen on into the held-out half.

```
bodycraft eval eval/k8s-zh/questions.md --split eval/k8s-zh/split.json --db data/k8s-zh.db --detail
```

**Result: the held-out half of the second round (49 questions).** Run once, after the
settings were committed (commit `bc13dd4`), with the shipped configuration (jieba,
`unit_share` 0.5, fingerprint `68304e49e44b5c6d`) and every other system at its best
`unit_share` on the 50 tuning questions; how those were chosen is under *Second round*
below. The 30 batch-2 questions are also reported on their own, because no result on them
had been seen before. Full reports:
[`heldout-2.md`](eval/k8s-zh/results/heldout-2.md) (49),
[`heldout-2-new.md`](eval/k8s-zh/results/heldout-2-new.md) (30).

| system (`unit_share`) | NDCG@10 | Hit@1 | Hit@10 | vs weights (W/T/L) | p | NDCG@10, 30 new | vs weights, 30 new | p |
|---|---|---|---|---|---|---|---|---|
| configured weights (0.5) | 0.606 | 0.57 | 0.90 | – | – | 0.601 | – | – |
| rank fusion of the four paths (1) | 0.502 | 0.43 | 0.80 | 7/12/30 | < 0.001 | 0.494 | 3/9/18 | 0.001 |
| section titles alone (0.25) | 0.495 | 0.47 | 0.82 | 10/9/30 | 0.002 | 0.492 | 5/6/19 | 0.007 |
| full text alone (0.75) | 0.469 | 0.39 | 0.84 | 12/5/32 | 0.004 | 0.481 | 8/4/18 | 0.08 |
| file name alone | 0.159 | 0.16 | 0.37 | 3/5/41 | < 0.001 | 0.168 | 1/4/25 | < 0.001 |
| directory path alone | 0.029 | 0.02 | 0.10 | 0/5/44 | < 0.001 | 0.037 | 0/4/26 | < 0.001 |

Six comparisons were fixed in advance (these five and the segmenter), so a p value has to
be below about 0.008 to count after a Bonferroni correction.

- **Hand-set weights beat rank fusion.** They win 30 questions and lose 7 (p < 0.001), and
  18 against 3 on the 30 untouched questions. The first round could not tell (5/1/13 on 19
  questions, p = 0.10). A plausible reason, not tested: fusion gives every path an equal
  vote, including the directory path, which alone almost never finds a relevant page; the
  weights give it little say. Beating rank fusion stays the bar for the weight search, and
  a fusion of only the paths that work would be a fairer baseline to add, chosen on tuning
  data.
- **Combining the paths beats any single path,** now clearly against section titles too
  (30 against 10, p = 0.002; 19 against 5 on the new 30). Against full text alone the
  result rests partly on the earlier questions: 32 against 12 on all 49, 18 against 8
  (p = 0.08) on the new 30.
- **The segmenters are level again on held-out data.** Under the weights, bigram pieces win
  12 questions and lose 16 (p = 0.57), and 6 against 11 on the new 30. jieba stays, as the
  rules say, but whether it matters is unsettled: ahead on tuning (23 against 11), level in
  both held-out runs.
- **`unit_share`:** 0 is worse for the third time (it wins 9 and loses 24 against 0.5,
  p = 0.01). 0.75 is slightly ahead here (15 against 6) as on tuning (15 against 10), never
  by enough to clear the bar on tuning data. It stays 0.5; the weight search will treat it
  as one more parameter.
- **Paraphrases score lowest in both halves, but the held-out gap is small:** 0.45, against
  0.51 for task questions, 0.52 for symptoms and 0.76 to 0.78 for terms and identifiers. On
  tuning the paraphrases scored 0.28. The literal paths' weakness is real but smaller and
  more variable than the first round's four questions per kind suggested.

**Rank fusion over only the paths that work.** The plausible reading above can be
tested. These rules were written before the run:

1. On the 50 tuning questions, rank fusion runs over every subset of two or three of the
   four paths, at every `unit_share` (`bodycraft eval ... --rrf-paths all`). The subset and
   value with the highest mean NDCG@10 become the baseline; a tie goes to fewer paths, then
   the lower value.
2. Then one held-out run: the configured weights against that fusion, on the 49 held-out
   questions. Those 49 have been reported on once already, and the idea for this baseline
   came from that report (the tuning half points the same way: there the weights beat full
   fusion 27 to 13). So it is a second look at the same questions, not a fresh test, and is
   reported as one.

Tuning result (full report:
[`tuning-fusion.md`](eval/k8s-zh/results/tuning-fusion.md)): of the 46 settings tried, the
best is section titles plus full text at `unit_share` 1, with NDCG@10 0.588, against 0.510
for fusion of all four paths at the same value and 0.622 for the configured weights. The
weights beat it on 22 questions and lose to it on 18 (p = 0.64). So on tuning data,
leaving out file name and path closes most of the gap, and adding either back lowers the
score (0.575 with file name, 0.532 with path). The best of 46 settings flatters itself on
the half it was picked from. The held-out run settles it, comparing the configured
weights with `section+fts` at `unit_share` 1:

```
bodycraft eval eval/k8s-zh/questions.md --split eval/k8s-zh/split-2.json --half heldout --db data/k8s-zh.db --unit-share 1 --rrf-paths section,fts
```

Held-out result, run once after the rules and the tuning result were committed (commit
`d4a38c3`; full report: [`heldout-fusion.md`](eval/k8s-zh/results/heldout-fusion.md)):

| 49 held-out questions | NDCG@10 | MRR | Hit@1 | Hit@10 | vs weights (W/T/L) | p |
|---|---|---|---|---|---|---|
| configured weights (0.5) | 0.606 | 0.688 | 0.57 | 0.90 | – | – |
| fusion of section titles and full text (1) | 0.585 | 0.681 | 0.57 | 0.88 | 17/10/22 | 0.52 |
| fusion of all four paths (1) | 0.502 | 0.573 | 0.43 | 0.80 | 7/12/30 | < 0.001 |

- **The tuning result replicates.** On both halves, leaving out file name and path closes
  most of the gap between rank fusion and the weights: 0.510 to 0.588 against 0.622 on
  tuning, 0.502 to 0.585 against 0.606 here. On neither half can the weights be told apart
  from this fusion (22 wins against 18 on tuning, 22 against 17 here), and here the two put
  a relevant page first equally often.
- **So the plausible reading holds:** rank fusion lost mainly because it gave paths that
  rarely find anything an equal vote, not because ranks carry less than the weighted rates.
  These are questions seen once before, as rule 2 says, so this is a second look rather
  than a fresh test.
- **The bar for the weight search is now this fusion, not fusion of all four paths.** The
  hand-set weights are ahead of it, but not by enough to show on 49 questions; a searched
  set of weights has to beat it on held-out data to justify the search.

**A tie-breaking bug, found while checking this run.** In the new report, full text alone at
`unit_share` 1 did not match the same row in `heldout-2.md`, on the same questions with
unchanged retrieval code. The cause: a file's best-unit rate added up term weights in the
order a Python set yields them. That order changes from one process to the next (string
hashing is randomised per process), and floating-point addition depends on order. Files
that should tie came out a last bit apart, so the tie was decided by that bit instead of
by path as intended; held-out q46 put its first relevant page 7th or 11th depending on the
run. The sum is now exact (`math.fsum`), and a test runs it under 16 hash seeds. Re-running
every published report with the fix changes 32 numbers in five of the nine reports, listed
in [`rerun-after-fsum.md`](eval/k8s-zh/results/rerun-after-fsum.md). None of them is quoted
in this README or was used to choose anything: the configured weights at `unit_share` 0.5
do not change in any report, nor does any comparison fixed in advance, apart from the MRR
of four-path fusion in the second round (0.572 to 0.573). The largest changes are in the
first round's held-out report, in rows at other settings (full text alone at 0.5 gains one
first place, Hit@1 0.42 to 0.47). The old code, run under many hash seeds, gives back each
published value under some seed, so each report is one of the outcomes it could give; the
published reports are left as they were run.

**The vector path: rules fixed before its first run.** [built] `bodycraft embed` embeds
every chunk, together with its section title, with BAAI/bge-small-zh-v1.5 (512 dimensions,
MIT licence, pinned to one revision, on the CPU): 17,574 chunks in about two and a half
minutes on the laptop above. A question is embedded the same way. A file scores the cosine
of its best chunk; the path's hits are the 100 files that score highest (a fixed cut, not
tuned), and their rate runs from 1 for the best file down towards 0 at the first file below
the cut. The rate is relative because raw cosines bunch together: on six questions written
for this check, none from the question set, the best file scored 0.65 to 0.76 and the 100th
0.48 to 0.65, so a cosine rate would add nearly the same to every hit. Only the weighted
profiles see this scale; the vector path's own ranking, and rank fusion, use only the order.
The same index and question give the same ranking from run to run (checked byte for byte
across processes). The path is off in the shipped weights (`"vector": false`, which leaves
their fingerprint as it was), and no result of it on the question set has been seen. These
rules were written before the first run:

1. **Question form, tuning half.** The model card suggests putting a retrieval instruction
   in front of short questions and leaves the choice to measurement. The vector path alone
   runs both ways; the instruction stays unless the plain question wins more of the 50
   questions, with p < 0.05, and has the higher mean NDCG@10. Everything below uses the form
   kept; if that is the plain one, rules 2 and 3 are run again with it, and only that run
   counts.
2. **On or off in the shipped weights.** The profiles have given the vector path a weight
   from the start, set by hand with the others (0.5 to 2.5 of each profile's 6).
   `weights+vector` is those profiles with the vector rates added, at `unit_share` 0.5. The
   shipped weights turn the path on only if `weights+vector` beats the literal weights on the
   tuning half by the same bar: more wins, p < 0.05, higher mean.
3. **Rank fusion with the vector path.** Fusion runs over every subset of the five paths
   that includes the vector path (15), at every `unit_share`. The highest mean NDCG@10 is the
   vector fusion; a tie goes to fewer paths, then the lower value.
4. **One held-out run, four comparisons fixed now:** the vector path alone against the
   configured weights; `weights+vector` against the configured weights; the vector fusion
   against the configured weights; and the vector fusion against the fusion of section titles
   and full text at `unit_share` 1, the current bar. With four, p has to be below 0.0125 to
   count. NDCG@10 by question type is reported for the vector path, paraphrases above all,
   since they are what it is for; with about ten questions per kind those are descriptions,
   not tests. The 49 held-out questions have been reported on twice, but no vector result on
   them, or on any question, has been seen.

The labels stay frozen. They list the pages the drafter and the reviewer judged relevant,
so a relevant page they missed counts as a miss for every system; a path that finds
different pages from the literal ones may lose more that way, and the run cannot tell. That
is a limit of a fixed label set, noted here before the numbers rather than after. The
tuning run (`--pair` adds a head-to-head comparison of two systems to the report):

```
bodycraft eval eval/k8s-zh/questions.md --split eval/k8s-zh/split-2.json --half tuning --db data/k8s-zh.db --vector --vector-query plain --rrf-paths all --pair vector:plain,vector --pair weights+vector@0.5,weights@0.5
```

Tuning result (full report: [`tuning-vector.md`](eval/k8s-zh/results/tuning-vector.md);
its 74 rows without the vector path match the earlier tuning reports exactly):

| 50 tuning questions | NDCG@10 | MRR | Hit@1 | Hit@10 | vs weights (W/T/L) | p |
|---|---|---|---|---|---|---|
| configured weights (0.5) | 0.622 | 0.694 | 0.60 | 0.90 | – | – |
| vector path alone, instruction in front | 0.582 | 0.713 | 0.60 | 0.90 | 21/8/21 | 1.00 |
| vector path alone, plain question | 0.553 | 0.683 | 0.58 | 0.90 | 20/7/23 | 0.76 |
| `weights+vector` (0.5) | 0.632 | 0.766 | 0.66 | 0.92 | 21/10/19 | 0.87 |
| fusion of section titles, full text and vector (1) | 0.668 | 0.805 | 0.72 | 0.94 | 27/10/13 | 0.04 |
| fusion of section titles and full text (1) | 0.588 | 0.705 | 0.56 | 0.92 | 18/10/22 | 0.64 |

- **Rule 1: the instruction stays.** The plain question wins 8 questions and loses 21
  (p = 0.02).
- **Rule 2: the path stays off in the shipped weights.** Added with the hand-set weights,
  it wins 21 questions and loses 19 (p = 0.87). It helps where the literal paths are weak
  (paraphrases 0.275 to 0.347, symptoms 0.556 to 0.611, terms 0.771 to 0.804) and costs
  where they are strong (task questions 0.729 to 0.656, identifiers 0.777 to 0.744). One
  hand-set weight trades the two against each other; whether a searched set of weights can
  keep the gain without the cost is a question for the weight search. (This pattern by kind
  did not replicate on the held-out half; see below.)
- **Rule 3: the vector fusion is section titles, full text and vector at `unit_share` 1,**
  the best of the 63 settings with the vector path and of all 109 fusion settings tried.
  It beats the configured weights on 27 questions and loses 13 (p = 0.04), and the fusion
  of section titles and full text at the same value on 29 against 7 (p < 0.001; from the
  held-out command below, run first on the tuning half to check it:
  [`tuning-vector-check.md`](eval/k8s-zh/results/tuning-vector-check.md)). The best of 63
  settings flatters itself on the half it was picked from; the held-out run settles it.
- **Alone, the vector path is level with the hand-set weights** (21 wins, 21 losses) and
  ahead of every literal path alone (the best, section titles at `unit_share` 0.25, scores
  0.539). On paraphrases it scores 0.340, against 0.266 for section titles alone and 0.219
  for full text alone (both at 0.5): better, and still its lowest kind. Its first place is
  never shared, where a literal path often ties.

The held-out run, with the four comparisons of rule 4 as `--pair` rows:

```
bodycraft eval eval/k8s-zh/questions.md --split eval/k8s-zh/split-2.json --half heldout --db data/k8s-zh.db --unit-share 1 --vector --rrf-paths section,fts,vector --rrf-paths section,fts --pair vector,weights@0.5 --pair weights+vector@0.5,weights@0.5 --pair rrf:section+fts+vector@1,weights@0.5 --pair rrf:section+fts+vector@1,rrf:section+fts@1 --detail
```

Held-out result, run once after the rules and the tuning result were committed (commit
`890c5c9`; full report: [`heldout-vector.md`](eval/k8s-zh/results/heldout-vector.md); its
18 rows without the vector path match `heldout-fusion.md` exactly):

| 49 held-out questions | NDCG@10 | MRR | Hit@1 | Hit@10 | vs weights (W/T/L) | p |
|---|---|---|---|---|---|---|
| configured weights (0.5) | 0.606 | 0.688 | 0.57 | 0.90 | – | – |
| vector path alone | 0.569 | 0.666 | 0.57 | 0.82 | 20/5/24 | 0.65 |
| `weights+vector` (0.5) | 0.657 | 0.746 | 0.67 | 0.92 | 26/7/16 | 0.16 |
| fusion of section titles, full text and vector (1) | 0.654 | 0.769 | 0.69 | 0.96 | 26/8/15 | 0.12 |
| fusion of section titles and full text (1) | 0.585 | 0.681 | 0.57 | 0.88 | 17/10/22 | 0.52 |

- **Adding the vector path to rank fusion is a clear gain, on both halves.** Section titles
  and full text with the vector path beat the same fusion without it on 31 questions and
  lose 6 (p < 0.001; 29 against 7 on tuning): NDCG@10 0.585 to 0.654, Hit@1 0.57 to 0.69.
  It is the one comparison of the four below 0.0125.
- **Against the hand-set weights, nothing is settled.** The vector fusion (26 wins against
  15, p = 0.12) and `weights+vector` (26 against 16, p = 0.16) are ahead of the weights on
  both halves, by 0.01 to 0.05 in mean NDCG@10, never by enough to count. Alone, the vector
  path is level with the weights again (20 against 24). The shipped weights keep it off, as
  rule 2 decided on tuning data; nothing is chosen from these numbers.
- **The tuning half's pattern by question kind does not replicate.** On tuning, adding the
  path helped paraphrases and cost task questions; here task questions gain most (0.514 to
  0.653) and paraphrases lose (0.452 to 0.417). Alone, the vector path scores 0.319 on
  paraphrases, below full text alone (0.426): on three of the ten (q21, q62, q64) full text
  puts a relevant page in the top two and the vector path puts it 14th or lower. Paraphrase
  is what vectors were expected to be good at (see *Why five paths*); on this set the
  evidence for it is mixed. With ten questions per kind, the figures by kind swing between
  halves far more than the totals, and the reading under rule 2 that rested on them should
  not be leaned on.
- **At the top of the list,** `weights+vector` puts a relevant page first on eight
  questions where the weights did not, and loses first place on three; four questions gain
  a relevant page in the top ten and three lose one.
- **The bar for the weight search.** A searched set of weights that uses the vector path
  now has to beat this fusion (0.654 here); one over the literal paths alone keeps the
  fusion of section titles and full text (0.585) as its bar.

**The weight search: rules fixed before its first run.** [built] `bodycraft tune`
(`tune.py`) searches the weights on the tuning half; it has no option to see the held-out
half. For a set of paths *in play* it searches the weight of each path in each of the four
profiles, and `unit_share` (0, 0.25, 0.5, 0.75 or 1). A path not in play gets weight 0, so
each profile still sums to 6 and all of it sits on paths that can score; the hand-set
weights leave 0.5 to 1 of each profile on the entity-graph path, which was not built then. There
are two searches: the four literal paths (16 weights), and those plus the vector path (20
weights, question with the instruction in front). The objective is mean NDCG@10 on the 50
tuning questions, computed as `bodycraft eval` computes it: a setting is scored with the
products added in the scorer's order, and for the configured weights the search's scores
match the evaluation's question by question (0.622 on average).

The method is the one planned above (step 4): a coarse stage to map the space, then a
genetic algorithm. With 16 to 20 weights a grid is out of reach (five values each would be
5^16 settings or more), so the coarse stage is random: per seed, 400 settings drawn
uniformly, then 40 generations of 40 settings starting from the best 40 of those (the best
2 kept unchanged each generation, tournaments of 3, children that take or blend their
parents' profiles and are then jittered). Five seeds (1 to 5) run independently, about
10,000 settings in all; the result is the best setting of the five runs (a tie goes to the
lower seed), and the spread across seeds is reported. These rules were written before the
first run:

1. **An honest estimate first.** The best of about 10,000 settings flatters itself on the
   questions it was picked on. So the whole search, all five seeds, is also run five times,
   each time on four fifths of the tuning questions, and its winner is scored on the fifth
   it did not see (folds dealt by kind, with questions that ask the same thing in other
   words kept in one fold; fold seed 1). Every tuning question then has an out-of-fold
   score from weights that never saw it.
2. **Adopting searched weights.** Searched weights replace the hand-set ones only if their
   out-of-fold scores beat the configured weights on the tuning half: more wins, p < 0.05,
   and a higher mean, the bar every setting so far has had to clear. The literal search
   decides the default weights file (`config/strategy_weights.json`), which has to run
   without the model. The vector search, if it passes, ships as a second file
   (`config/strategy_weights_vector.json`, used with `--config`), because turning the path
   on in the default would make the model a requirement of `bodycraft search`.
3. **The bars, reported.** The out-of-fold scores are also compared with the fusion each
   search has to beat: section titles and full text at `unit_share` 1 for the literal
   search, those and the vector path for the vector search.
4. **One held-out run, four comparisons fixed now** (p below 0.0125 to count): the searched
   vector weights against the fusion of section titles, full text and vector at
   `unit_share` 1, and against the configured weights; the searched literal weights against
   the fusion of section titles and full text at `unit_share` 1, and against the configured
   weights. Each seed's best weights are run on the held-out half too, to show the spread
   there; they are descriptions, not tests. The 49 held-out questions have been reported on
   three times; no searched weights have been run on them.

The two tuning runs (each writes its chosen weights and every seed's best to
`eval/k8s-zh/search/`, refusing to overwrite):

```
bodycraft tune eval/k8s-zh/questions.md --split eval/k8s-zh/split-2.json --db data/k8s-zh.db --paths literal --bar section,fts@1 --out eval/k8s-zh/search/literal
bodycraft tune eval/k8s-zh/questions.md --split eval/k8s-zh/split-2.json --db data/k8s-zh.db --paths vector --bar section,fts,vector@1 --out eval/k8s-zh/search/vector
```

Tuning result (full reports:
[`tuning-search-literal.md`](eval/k8s-zh/results/tuning-search-literal.md),
[`tuning-search-vector.md`](eval/k8s-zh/results/tuning-search-vector.md); the weights files
are in [`eval/k8s-zh/search/`](eval/k8s-zh/search/)). "In sample" is the best setting
scored on the questions it was picked on; "out of fold" is rule 1's estimate.

| 50 tuning questions | configured weights | searched, in sample | searched, out of fold | out of fold vs configured (W/T/L) | p | its bar | out of fold vs bar (W/T/L) | p |
|---|---|---|---|---|---|---|---|---|
| literal paths | 0.622 | 0.668 | 0.629 | 17/18/15 | 0.86 | fusion of section titles and full text, 0.588 | 22/11/17 | 0.52 |
| literal and vector paths | 0.622 | 0.724 | 0.656 | 22/13/15 | 0.32 | fusion of those and vector, 0.668 | 19/13/18 | 1.00 |

- **Rule 2: the hand-set weights stay, in both cases.** Neither search's out-of-fold weights
  clear the bar against them (17 wins to 15, p = 0.86; 22 to 15, p = 0.32), so the default
  weights file is unchanged and no second file ships.
- **Most of what the search finds is these 50 questions.** In sample, the searched weights
  are 0.046 (literal) and 0.102 (with vector) ahead of the configured ones; out of fold,
  0.007 and 0.034. Picking the best of about 9,500 distinct settings on 50 questions adds
  0.04 to 0.07 by itself.
- **The seeds agree on the score, not on the weights.** The five runs of each search end
  within 0.004 (literal) and 0.006 (with vector) of each other, but their weights do not:
  the file path's weight in the `balanced` profile, for one, runs from 0.06 to 2.07 across
  the vector search's seeds and from 0.09 to 2.05 across the literal search's. Many
  different weightings score about the same, so 50 questions do not pin the weights down,
  and no single searched weight should be read as a finding. Two things do repeat across seeds: `unit_share` 0.75 in all
  five literal runs, and a small weight on the vector path (at most 1.02 of 6 in any
  profile of any run; the hand-set `semantic` profile gives it 2.5).
- **Against the bars, level.** Out of fold, the vector search is level with the
  parameter-free fusion of section titles, full text and vector (0.656 against 0.668, 19
  wins to 18). On this set, rank fusion over the right paths does as well as twenty
  searched weights, without any tuning.

The held-out run follows rule 4; it decides nothing, and reports how the searched weights
do on questions no search has seen. The same command, run first on the tuning half to
check it ([`tuning-search-check.md`](eval/k8s-zh/results/tuning-search-check.md)),
gives back each searched file's in-sample score exactly, so `bodycraft eval` scores the
written files as the search did:

```
bodycraft eval eval/k8s-zh/questions.md --split eval/k8s-zh/split-2.json --half heldout --db data/k8s-zh.db --unit-share 1 --vector --rrf-paths section,fts,vector --rrf-paths section,fts --weights searched-vector=eval/k8s-zh/search/vector-best.json --weights searched-literal=eval/k8s-zh/search/literal-best.json --weights vector-seed1=eval/k8s-zh/search/vector-seed1.json --weights vector-seed2=eval/k8s-zh/search/vector-seed2.json --weights vector-seed3=eval/k8s-zh/search/vector-seed3.json --weights vector-seed4=eval/k8s-zh/search/vector-seed4.json --weights vector-seed5=eval/k8s-zh/search/vector-seed5.json --weights literal-seed1=eval/k8s-zh/search/literal-seed1.json --weights literal-seed2=eval/k8s-zh/search/literal-seed2.json --weights literal-seed3=eval/k8s-zh/search/literal-seed3.json --weights literal-seed4=eval/k8s-zh/search/literal-seed4.json --weights literal-seed5=eval/k8s-zh/search/literal-seed5.json --pair weights:searched-vector,rrf:section+fts+vector@1 --pair weights:searched-vector,weights@0.5 --pair weights:searched-literal,rrf:section+fts@1 --pair weights:searched-literal,weights@0.5 --detail
```

Held-out result, run once after the rules, the tuning result and this command were
committed (commit `7c9b234`; full report:
[`heldout-search.md`](eval/k8s-zh/results/heldout-search.md); its 74 rows shared with
`heldout-vector.md` match exactly). This is the fourth report on these 49 questions, and
the first with searched weights.

| 49 held-out questions | NDCG@10 | MRR | Hit@1 | Hit@10 | tuning: in sample | tuning: out of fold |
|---|---|---|---|---|---|---|
| configured weights (0.5) | 0.606 | 0.688 | 0.57 | 0.90 | 0.622 | – |
| `weights+vector`, hand-set weights with the vector path on (0.5) | 0.657 | 0.746 | 0.67 | 0.92 | 0.632 | – |
| searched weights, literal paths | 0.618 | 0.709 | 0.61 | 0.90 | 0.668 | 0.629 |
| searched weights, literal and vector paths | 0.676 | 0.739 | 0.63 | 0.94 | 0.724 | 0.656 |
| fusion of section titles and full text (1) | 0.585 | 0.681 | 0.57 | 0.88 | 0.588 | – |
| fusion of section titles, full text and vector (1) | 0.654 | 0.769 | 0.69 | 0.96 | 0.668 | – |

| the four comparisons fixed in advance | NDCG@10 | W/T/L | p | below 0.0125 |
|---|---|---|---|---|
| searched vector weights vs fusion of section titles, full text and vector (1) | 0.676 vs 0.654 | 26/7/16 | 0.16 | no |
| searched vector weights vs configured weights (0.5) | 0.676 vs 0.606 | 27/13/9 | 0.004 | **yes** |
| searched literal weights vs fusion of section titles and full text (1) | 0.618 vs 0.585 | 27/9/13 | 0.04 | no |
| searched literal weights vs configured weights (0.5) | 0.618 vs 0.606 | 16/19/14 | 0.86 | no |

- **The one comparison that counts mixes two changes.** The searched vector weights beat
  the configured weights on 27 questions and lose 9 (p = 0.004, the only one of the four
  below 0.0125). But the configured weights keep the vector path off, and the searched ones
  turn it on as well as retuning every weight. In the same run, the hand-set weights with
  the path on (`weights+vector`) already score 0.657, so of the 0.070 gap, 0.051 comes
  without any search and 0.019 is left for it. No comparison between the searched weights
  and `weights+vector` was fixed in advance, so none is tested here. Rule 2 was decided on
  the tuning half and stands: the shipped weights are unchanged.
- **Against parameter-free rank fusion, still not shown.** The searched vector weights are
  0.022 ahead of the fusion of section titles, full text and vector (26 wins to 16, p =
  0.16); out of fold on tuning they were level. The searched literal weights are 0.033
  ahead of the literal fusion (27 to 13, p = 0.04): suggestive, not past the corrected
  threshold. On this set, twenty searched weights have not yet shown that they beat rank
  fusion over the right paths.
- **Searching the literal weights bought nothing.** 0.618 against the configured 0.606,
  16 wins to 14 (p = 0.86), close to what cross-validation predicted on tuning (0.629
  against 0.622, 17 to 15). The out-of-fold estimate was the honest number; the in-sample
  0.668 was not.
- **The seeds score alike here too.** Each seed's best weights, run as descriptions: literal
  0.618 to 0.624, with vector 0.659 to 0.679 (each of the five vector runs ahead of the
  configured weights by 26 to 29 wins against 9 to 11 losses). Weights that differ widely
  score about the same on unseen questions as well, which fits the tuning reading: the
  score surface is flat, and 50 questions do not pin the weights down. Which seed happens
  to score best here is not used for anything.

**Ablation: rules fixed before its first run.** [built] `bodycraft eval --ablate` switches
one component of the configured weights off at a time and keeps everything else, at the
configured `unit_share` (0.5) and segmenter (jieba). A path is switched off by taking out
its rates, so a file that only it found leaves the candidates; the other weights are not
rescaled, so the missing path is the only change. File name and file path are scored as
two dimensions, so each is switched off on its own. A profile is switched off by dropping
it from the max-merge. Each variant is compared question by question with the system it
was taken from.

The system tested is the one that ships: the hand-set weights with the vector path off,
four literal paths and four profiles. The same is done, as a description, to those
weights with the vector path on (`weights+vector`: five paths, four profiles); its vector
row is the comparison of `weights+vector` with `weights` already reported, reached by
another route.

1. **Earning its place.** On the tuning half, a component earns its place if switching it
   off loses: more questions worse than better, p < 0.05. A component that is level is
   "not shown to earn its place on this set", which is not the same as shown to be useless.
2. **The shipped weights change only if switching a component off clearly helps**: more
   questions better than worse, p < 0.05, and a higher mean NDCG@10 on the tuning half,
   the bar every change has had to clear. The variant that was measured is then what
   ships: the path's weight set to 0 in every profile, or the profile removed. No code is
   deleted on this corpus alone: its file names and paths are English and its questions
   Chinese, so those two paths rarely fire here (alone, 0.202 and 0.072 on the tuning
   half), which says more about the corpus than about the paths.
3. **Known before running.** With the vector path off, `precise` gives every literal path
   at least the weight that `semantic` and `multi` give it, so neither can raise a file's
   score above what `precise` gives it: switching either off must change nothing, and the
   run checks that it does not. `balanced` can raise a file's score only where its path
   rate exceeds its other three literal rates together. The shipped four-profile merge is
   therefore close to `precise` alone by construction; the profile rows measure how close.
4. **One held-out run, four comparisons fixed now** (p below 0.0125 to count): each of the
   four literal paths switched off the shipped weights, against the shipped weights. Every
   other row is a description. These 49 questions have been reported on four times, and
   each path's rank of the first relevant page on every one of them is published, so this
   is a weaker test than a first look.

The tuning run:

```
bodycraft eval eval/k8s-zh/questions.md --split eval/k8s-zh/split-2.json --db data/k8s-zh.db --unit-share 0.5 --vector --ablate --detail
```

Tuning result (full report: [`tuning-ablation.md`](eval/k8s-zh/results/tuning-ablation.md);
its eight rows without ablation match `tuning-vector.md` exactly). "Helped" counts the
questions that score lower without the component, "hurt" those that score higher.

| shipped weights, 0.622 on the 50 tuning questions; switched off | NDCG@10 without | change | helped / no change / hurt | p | rule 1 |
|---|---|---|---|---|---|
| section titles (path) | 0.500 | −0.121 | 33/11/6 | < 0.001 | earns its place |
| full text (path) | 0.563 | −0.059 | 27/12/11 | 0.01 | earns its place |
| file name (path) | 0.583 | −0.038 | 15/25/10 | 0.42 | not shown |
| file path (path) | 0.621 | −0.001 | 5/41/4 | 1.00 | not shown |
| `precise` (profile) | 0.612 | −0.010 | 7/39/4 | 0.55 | not shown |
| `balanced` (profile) | 0.622 | 0.000 | 0/50/0 | 1.00 | changes nothing |
| `multi` (profile) | 0.622 | 0.000 | 0/50/0 | 1.00 | changes nothing, as rule 3 requires |
| `semantic` (profile) | 0.622 | 0.000 | 0/50/0 | 1.00 | changes nothing, as rule 3 requires |

- **Rule 2: nothing changes.** Switching no component off helps, so the shipped weights are
  unchanged.
- **Two paths carry the ranking.** Without section titles, 33 questions get worse and 6
  better (0.622 to 0.500); without full text, 27 and 11 (to 0.563). Both earn their place
  under rule 1, and they are the two paths the rank-fusion baseline chose on its own.
- **The file name helps some questions and costs others.** Switching it off lowers the mean
  by 0.038, but 10 questions improve against 15 that get worse (p = 0.42). The ones it
  helps are spread over every kind, troubleshooting most (6 of 15; troubleshooting
  questions fall from 0.556 to 0.464 without it).
- **The file path does nothing here.** 41 of 50 questions are unchanged, and the rest split
  5 to 4. A Chinese question rarely matches an English path; as rule 2 says, that is a
  fact about this corpus, and the path stays.
- **With the vector path off, the four-profile merge is in practice one profile.**
  `semantic` and `multi` change nothing, as they must; `balanced` changes nothing on these
  50 questions either. Switching `precise` itself off leaves the best of `multi` and
  `balanced`, a similar weighting, and costs 0.010 (7 worse, 4 better). The merge earns
  nothing in the configuration that ships.

The same weights with the vector path on, as a description (0.632 with every component):

| `weights+vector`, switched off | NDCG@10 without | change | helped / no change / hurt | p |
|---|---|---|---|---|
| section titles | 0.605 | −0.027 | 19/24/7 | 0.03 |
| full text | 0.612 | −0.021 | 18/25/7 | 0.04 |
| file name | 0.617 | −0.015 | 7/40/3 | 0.34 |
| file path | 0.632 | −0.001 | 1/47/2 | 1.00 |
| vector | 0.622 | −0.011 | 21/10/19 | 0.87 |
| `precise` | 0.626 | −0.006 | 1/48/1 | 1.00 |
| `balanced`, `multi` | 0.632 | 0.000 | 0/50/0 | 1.00 |
| `semantic` | 0.671 | +0.039 | 13/18/19 | 0.38 |

- **Switching the vector path off gives back `weights`** (0.622, the same 21 questions
  against 19 as the vector path's rule 2), a check that the two routes agree.
- **Dropping the `semantic` profile raises `weights+vector`** from 0.632 to 0.671: 19
  questions improve, 13 get worse (p = 0.38), and four of the five kinds gain, paraphrases
  included (0.347 to 0.422; term questions are level, 0.804 to 0.802). The hand-set
  `semantic` profile gives the vector path 2.5 of its 6, so a file the vector path alone
  likes can win through it; the weight search never gave the vector path more than 1.02.
  This is a description on the tuning half: nothing is chosen from it, and the vector path
  stays off.

The held-out run (rule 4's four comparisons are the first four rows of its ablation
section), pinned before it ran:

```
bodycraft eval eval/k8s-zh/questions.md --split eval/k8s-zh/split-2.json --half heldout --db data/k8s-zh.db --unit-share 0.5 --vector --ablate --detail
```

Held-out result, run once after the rules, the tuning result and this command were
committed (commit `dbb0c92`; full report:
[`heldout-ablation.md`](eval/k8s-zh/results/heldout-ablation.md); its eight rows without
ablation and its per-question ranks match `heldout-vector.md` exactly). This is the fifth
report on these 49 questions, with the caveat of rule 4.

| shipped weights, 0.606 on the 49 held-out questions; switched off | NDCG@10 without | change | helped / no change / hurt | p | below 0.0125 | tuning half |
|---|---|---|---|---|---|---|
| section titles (path) | 0.494 | −0.112 | 31/6/12 | 0.005 | **yes** | 33/11/6 |
| full text (path) | 0.508 | −0.098 | 29/11/9 | 0.002 | **yes** | 27/12/11 |
| file name (path) | 0.588 | −0.019 | 14/24/11 | 0.69 | no | 15/25/10 |
| file path (path) | 0.610 | +0.003 | 0/48/1 | 1.00 | no | 5/41/4 |
| `precise` (profile) | 0.607 | +0.001 | 5/40/4 | 1.00 | – | 7/39/4 |
| `balanced`, `multi`, `semantic` (profiles) | 0.606 | 0.000 | 0/49/0 | 1.00 | – | 0/50/0 |

- **Section titles and full text earn their place again, past the corrected threshold.**
  Without section titles, 31 questions get worse and 12 better (p = 0.005); without full
  text, 29 and 9 (p = 0.002).
- **They carry different questions.** Without section titles, term questions fall from
  0.777 to 0.583, as on tuning (0.771 to 0.590), and how-to questions from 0.514 to 0.326.
  Without full text, paraphrases fall from 0.452 to 0.184, a far larger drop than on
  tuning (0.275 to 0.239).
- **The file name: the same picture as on tuning.** 0.019 lower without it, 14 questions
  worse and 11 better (p = 0.69): it helps some questions and costs others, and is not
  shown to earn its place on this corpus.
- **The file path: nothing.** 48 of the 49 questions are unchanged, and the one that
  changes (q81) scores higher without it.
- **The profile merge is one profile in practice, on both halves.** `balanced`, `multi`
  and `semantic` change no question; switching `precise` off moves nine, five down and four
  up, and the mean by 0.001.

The same weights with the vector path on, as a description (0.657 with every component):

| `weights+vector`, switched off | NDCG@10 without | change | helped / no change / hurt | p | tuning half |
|---|---|---|---|---|---|
| section titles | 0.639 | −0.018 | 18/24/7 | 0.04 | 19/24/7 |
| full text | 0.626 | −0.031 | 26/17/6 | < 0.001 | 18/25/7 |
| file name | 0.651 | −0.005 | 6/40/3 | 0.51 | 7/40/3 |
| file path | 0.657 | −0.000 | 1/48/0 | 1.00 | 1/47/2 |
| vector | 0.606 | −0.050 | 26/7/16 | 0.16 | 21/10/19 |
| `precise` | 0.657 | +0.000 | 0/48/1 | 1.00 | 1/48/1 |
| `balanced`, `multi` | 0.657 | 0.000 | 0/49/0 | 1.00 | 0/50/0 |
| `semantic` | 0.672 | +0.015 | 16/10/23 | 0.34 | 13/18/19 |

- **Switching the vector path off gives back `weights`** (0.606; 26 questions against 16,
  as in the vector path's held-out run).
- **Dropping `semantic` raises `weights+vector` again, by less**: 0.657 to 0.672, 23
  questions better and 16 worse (p = 0.34). The direction repeats on both halves; the
  pattern by kind does not: here paraphrases (0.417 to 0.491), identifiers and
  troubleshooting gain, while how-to (0.653 to 0.611) and term questions (0.877 to 0.850)
  lose. It remains a description, and the vector path stays off.

**The graph path: rules fixed before its first run.** [built] `bodycraft graph CORPUS_DIR
--db DB` (`graph.py`) reads the corpus's own glossary and the tags its pages carry, and
stores an entity graph in the index; no entity in it was chosen here. The Kubernetes
documentation keeps one page per term under `reference/glossary`, and pages tag the terms
they use with a shortcode that names the entry. On this corpus:

- **Entities** are the 162 glossary entries, each known by its file name, ignoring case,
  which is what the tags use: ten entries carry an `id` that differs from their file name
  by more than letter case, the tags that name one of them use the file name, and none
  uses such an `id`.
- **Names** are the parts of an entry's title and `aka` aliases, split at brackets and
  semicolons, plus its file name, plus the run-together spelling of an English name of two
  or more capitalised words (`Persistent Volume` → `PersistentVolume`); names shorter than
  two characters are dropped. 473 names; no name belongs to two entities.
- **Links.** A file is linked to an entity at 1.0 if it is the page the entry's `full_link`
  points to (directly, or through the `aliases` a moved page declares), and at 0.5 if it
  tags the term outside HTML comments or is the entry's own page; the stronger link
  counts. 1,387 links on 480 of the 1,697 files. 100 entries have a home page in the
  corpus and 62 do not: 41 give no link, 15 link to another site, 6 to an address no page
  in the corpus has. Every tag names a known entry.
- **A question's entities** are found by reading it left to right and taking, at each
  position, the longest name that starts there, ignoring case; an English name must not run
  on into a longer word (`Pod` is not found in `PodSecurity`).
- **Rate.** A file's rate is the share of the question's entities it is linked to, each
  at its link's strength and weighted by the rarity weight the literal paths give a term,
  counting the files linked to the entity. A file that is the home page of every entity the
  question names scores 1.
- **Not built:** following relations from one entity to another. The design this
  re-implements took that step out of its ranking, and so does this one.

The path is off by default (`"graph": true` turns it on), and a weights file with it off
keeps its fingerprint, so earlier reports still reproduce: three of them
(`tuning-vector.md`, `tuning-search-check.md`, `tuning-ablation.md`) were re-run with the
graph code in place and match byte for byte, the date aside. The extraction rules were fixed
from the glossary and the pages alone, before any question was run through the path. Three
of them came from checking the extraction against the corpus, by asking why an entry had no
home page or a tag named no entry: one entry spells the key `full-link`, one moved page is
found only through its `aliases`, and tags name entries by file name.

One risk is visible in the data before any run. The glossary defines common words as terms
(`资源`, `名称`, `对象`, `服务`, `容器`), so most questions will name some entity, and `Pod`
alone is linked to 100 files. Only the rarity weight tempers them. No stop list is chosen by
hand, because choosing one would be choosing the entities.

1. **Shipping.** The shipped weights turn the graph path on only if `weights+graph` (the
   hand-set weights with the graph path's rates added, at the shipped `unit_share`, 0.5)
   beats `weights` on the tuning half: more questions better than worse, p < 0.05, and a
   higher mean NDCG@10. The graph weights in the profiles are the hand-set ones (0.5 in
   `precise` and `semantic`, 1 in `multi` and `balanced`), never tuned; tuning them is not
   part of this step.
2. **Against the bar.** The rank fusion of section titles, full text and graph is compared
   with the fusion of section titles and full text, both at `unit_share` 1: the
   parameter-free bar since the rank-fusion round. On the tuning half this is a
   description.
3. **Descriptions.** The graph path alone, and the ablation of `weights+graph` (each path
   and each profile switched off in turn), describe what the path does; nothing is chosen
   from them.
4. **One held-out run, two comparisons fixed now** (p below 0.025 to count): `weights+graph`
   against `weights` at 0.5, and `rrf:section+fts+graph@1` against `rrf:section+fts@1`,
   whatever the tuning half shows. Every other row is a description. That run will be the
   sixth report on these 49 questions, and each path's rank of the first relevant page on
   every one of them is already published, so it is a weaker test than a first look.

The tuning run:

```
bodycraft eval eval/k8s-zh/questions.md --split eval/k8s-zh/split-2.json --db data/k8s-zh.db --unit-share 1 --graph --rrf-paths section,fts --rrf-paths section,fts,graph --pair weights+graph@0.5,weights@0.5 --pair rrf:section+fts+graph@1,rrf:section+fts@1 --ablate --detail
```

Tuning result (full report: [`tuning-graph.md`](eval/k8s-zh/results/tuning-graph.md); every
row and per-question rank it shares with `tuning-ablation.md` matches exactly):

| on the 50 tuning questions | NDCG@10 | against | NDCG@10 | better / same / worse | p |
|---|---|---|---|---|---|
| `weights+graph` (rule 1) | 0.613 | `weights` | 0.622 | 15/17/18 | 0.73 |
| `rrf:section+fts+graph@1` (rule 2) | 0.486 | `rrf:section+fts@1` | 0.588 | 12/9/29 | 0.01 |
| `graph` alone | 0.224 | `weights` | 0.622 | 6/6/38 | < 0.001 |

- **Rule 1: the graph path stays off.** Added to the hand-set weights it is level: 15
  questions better, 18 worse, the mean 0.009 lower. Term questions gain (0.771 to 0.800)
  and how-to questions a little (0.729 to 0.743); troubleshooting questions lose (0.556 to
  0.493), and identifiers too (0.777 to 0.753).
- **In rank fusion it costs.** Adding the graph to the fusion of section titles and full
  text lowers it from 0.588 to 0.486, 29 questions worse and 12 better (p = 0.01). Rank
  fusion gives every path an equal vote, and the graph's ranking is a weak one; as with
  the file name and path in plain `rrf`, a weak path with an equal vote pulls the fusion
  down.
- **Alone, the graph is a narrow path.** 0.224 NDCG@10, near the file name's 0.202, with a
  relevant page in the top ten for 20 of the 50 questions. It does best on term questions
  (0.461), which name a glossary term by construction, and worst on paraphrases (0.107)
  and identifiers (0.138).
- **The ablation of `weights+graph`, as a description.** Switching the graph off gives back
  `weights` exactly (0.622), a check that the two routes agree. Section titles and full text
  still carry the ranking (0.117 and 0.099 lower without them). With the graph on, the
  profiles begin to matter: without `precise` the mean falls by 0.029 (17 questions worse,
  10 better), and without `multi`, one of the two profiles that give the graph twice
  `precise`'s weight, it rises to 0.619 (8 better, 3 worse).

The held-out run (rule 4's two comparisons are the two rows of its "Pairs compared"
section), pinned before it ran:

```
bodycraft eval eval/k8s-zh/questions.md --split eval/k8s-zh/split-2.json --half heldout --db data/k8s-zh.db --unit-share 1 --graph --rrf-paths section,fts --rrf-paths section,fts,graph --pair weights+graph@0.5,weights@0.5 --pair rrf:section+fts+graph@1,rrf:section+fts@1 --ablate --detail
```

Held-out result, run once after the rules, the tuning result and this command were
committed (commit `17c62c3`; full report: [`heldout-graph.md`](eval/k8s-zh/results/heldout-graph.md);
every row and per-question rank it shares with `heldout-ablation.md` and `heldout-vector.md`
matches exactly). This is the sixth report on these 49 questions, with the caveat of rule 4.

| on the 49 held-out questions | NDCG@10 | against | NDCG@10 | better / same / worse | p | below 0.025 | tuning half |
|---|---|---|---|---|---|---|---|
| `weights+graph` | 0.594 | `weights` | 0.606 | 11/24/14 | 0.69 | no | 15/17/18 |
| `rrf:section+fts+graph@1` | 0.468 | `rrf:section+fts@1` | 0.585 | 11/11/27 | 0.01 | **yes, worse** | 12/9/29 |
| `graph` alone (a description) | 0.188 | `weights` | 0.606 | 5/5/39 | < 0.001 | – | 6/6/38 |

- **Added to the hand-set weights, level again.** 11 questions better, 14 worse, the mean
  0.012 lower. Which kinds gain does not repeat: here identifiers gain (0.760 to 0.785) and
  term questions lose (0.777 to 0.746), the reverse of the tuning half. The graph path
  stays off.
- **In rank fusion it costs, past the corrected threshold.** Adding the graph to the fusion
  of section titles and full text lowers it from 0.585 to 0.468, 27 questions worse and 11
  better (p = 0.01), as on the tuning half. On this corpus the graph is a path to leave out
  of an equal-vote fusion.
- **Alone, narrow on both halves.** 0.188 NDCG@10 (0.224 on tuning), with a relevant page in
  the top ten for 21 of the 49 questions; best on term questions (0.381), close to nothing
  on paraphrases (0.064) and troubleshooting (0.084).
- **The ablation of `weights+graph`, as a description, repeats the tuning half's picture.**
  Switching the graph off gives back `weights` (0.606). Without `precise` the mean falls by
  0.024 (17 questions worse, 8 better); without `multi` it rises to 0.604 (6 better, 3
  worse). Section titles and full text carry the ranking (0.103 and 0.124 lower without
  them).

What this shows is narrow. On this corpus, a graph whose entities are the documentation's
own 162 glossary terms adds nothing measurable to the hand-set weights, and makes rank
fusion worse. It does not show that an entity graph cannot help: these entities are few
and coarse, several are common words, and finer entities (API fields, commands, error
messages) were not tried.

**Batch 3: a fresh test set, rules fixed before its pages were drawn.** The
49 held-out questions have now been reported on six times, so a third batch of 60 questions
is written as a test set no result has been seen for. What 60 questions can show was worked
out before the draw. With each question better, the same or worse in the proportions the
held-out half showed, a simulated sign test (4,000 runs) at the corrected threshold below
finds the large effects almost always and the small ones almost never. Batch 3 therefore
replicates the large findings. It cannot settle the small gaps the held-out half left open,
and a level result on those will mean "not shown", not "no difference".

- **Pages.** `scripts/draw_targets.py` with seed 20261209 (the date, set before the draw),
  run once on the label file as it stands with 100 questions, so pages that answer one of
  them are left out. Quotas: 12 questions of each type. Pages are taken in drawn order and
  each gets one question it answers, of a type that suits it, as for batch 2; every page
  looked at is logged in `eval/k8s-zh/draw-batch3.md`.
- **Drafting and review** as for batch 2: drafted from the drawn page, page titles, the
  folder structure and the pages the drawn page links to, without running bodycraft; no
  batch-3 question is run through bodycraft before its labels are frozen. A question dropped
  in review is not replaced, so the review cannot steer which pages the batch covers.
- **Split.** Every confirmed batch-3 question goes into the held-out half (`bodycraft split
  --extend split-2.json --into heldout`, giving `split-3.json`), and batch 3 is evaluated
  on its own (`--only-new`). The tuning half is unchanged, and nothing is chosen from batch 3.
- **Four comparisons, fixed now** (p below 0.0125 to count), each a held-out finding to
  replicate; the simulated power at 60 questions is in brackets:
  1. `rrf:section+fts+vector@1` against `rrf:section+fts@1` (0.99): the vector path lifts
     rank fusion.
  2. `weights@0.5` against `rrf@0.5` (0.97): the hand-set weights beat four-path fusion.
  3. `weights-section@0.5` against `weights@0.5` (0.73): section titles earn their place.
  4. `weights-fts@0.5` against `weights@0.5` (0.86): full text earns its place.
- **Descriptions, with their power stated now:** `weights+vector` against `weights` (0.17);
  `weights+vector-semantic` against `weights+vector` (0.08); `weights:searched-vector`
  against `weights+vector` (a held-out gap of 0.019, close to the 0.015 of the one before it, so
  likewise rarely detected);
  `weights+graph` against `weights` (0.02); `rrf:section+fts+graph@1` against
  `rrf:section+fts@1` (0.61, for harm).

The run, pinned before the draw (its nine pairs are the comparisons above, in that order):

```
bodycraft eval eval/k8s-zh/questions.md --split eval/k8s-zh/split-3.json --half heldout --only-new --db data/k8s-zh.db --unit-share 0.75,1 --vector --graph --rrf-paths section,fts --rrf-paths section,fts,vector --rrf-paths section,fts,graph --weights searched-vector=eval/k8s-zh/search/vector-best.json --ablate --pair rrf:section+fts+vector@1,rrf:section+fts@1 --pair weights@0.5,rrf@0.5 --pair weights-section@0.5,weights@0.5 --pair weights-fts@0.5,weights@0.5 --pair weights+vector@0.5,weights@0.5 --pair weights+vector-semantic@0.5,weights+vector@0.5 --pair weights:searched-vector,weights+vector@0.5 --pair weights+graph@0.5,weights@0.5 --pair rrf:section+fts+graph@1,rrf:section+fts@1 --detail
```

**Batch 3 result: the four large findings replicate.** Run once, after the rules and this
command were committed (commit `f8848b3`) and the reviewed labels were frozen in
`split-3.json` (labels digest `33144393e78bc606`). Full report:
[`heldout-batch3.md`](eval/k8s-zh/results/heldout-batch3.md). The review confirmed 58 of
the 60 questions, two short of the 60 the power figures assumed. Switching the vector path
off `weights+vector`, and the graph off `weights+graph`, gives back `weights` exactly
(0.628), a check that the routes agree. The first four rows are the comparisons fixed
above; the other five are descriptions.

| on the 58 batch-3 questions | NDCG@10 | against | NDCG@10 | better / same / worse | p | below 0.0125 | held-out half (49) |
|---|---|---|---|---|---|---|---|
| 1. `rrf:section+fts+vector@1` | 0.681 | `rrf:section+fts@1` | 0.611 | 34/14/10 | < 0.001 | **yes, better** | 0.654 against 0.585, 31/12/6 |
| 2. `weights@0.5` | 0.628 | `rrf@0.5` | 0.423 | 42/9/7 | < 0.001 | **yes, better** | 0.606 against 0.492, 30/12/7 |
| 3. `weights-section@0.5` | 0.528 | `weights@0.5` | 0.628 | 11/8/39 | < 0.001 | **yes, worse** | 0.494 against 0.606, 12/6/31 |
| 4. `weights-fts@0.5` | 0.459 | `weights@0.5` | 0.628 | 7/14/37 | < 0.001 | **yes, worse** | 0.508 against 0.606, 9/11/29 |
| `weights+vector@0.5` | 0.686 | `weights@0.5` | 0.628 | 35/7/16 | 0.011 | – | 0.657 against 0.606, 26/7/16 |
| `weights+vector-semantic@0.5` | 0.727 | `weights+vector@0.5` | 0.686 | 25/18/15 | 0.15 | – | 0.672 against 0.657, 23/10/16 |
| `weights:searched-vector` | 0.679 | `weights+vector@0.5` | 0.686 | 23/16/19 | 0.64 | – | 0.676 against 0.657, not paired |
| `weights+graph@0.5` | 0.601 | `weights@0.5` | 0.628 | 13/29/16 | 0.71 | – | 0.594 against 0.606, 11/24/14 |
| `rrf:section+fts+graph@1` | 0.423 | `rrf:section+fts@1` | 0.611 | 7/14/37 | < 0.001 | – | 0.468 against 0.585, 11/11/27 |

- **All four replicate, each well past the corrected threshold.** The vector path lifts the
  fusion of section titles and full text by 0.070 (34 questions better, 10 worse); the
  hand-set weights beat four-path fusion by 0.205 (42 against 7); without section titles
  the weights lose 0.100 (39 questions worse, 11 better), and without full text 0.169 (37
  worse, 7 better). Every gap points the way it did on the held-out half, at about the same
  size or larger.
- **The two paths carry different questions again.** Without section titles, identifiers
  (0.747 to 0.589) and term questions (0.859 to 0.724) fall most. Without full text,
  troubleshooting (0.622 to 0.388) and term questions (0.859 to 0.645) fall most, and
  paraphrases lose almost half (0.375 to 0.208).
- **The vector path added to the weights: ahead on a second unseen set, still a
  description.** 0.628 to 0.686, 35 questions better and 16 worse (p = 0.011). Had it been
  one of the four comparisons it would pass 0.0125; it was not (its power was put at 0.17,
  so it was left as a description), and clearing a threshold it was not held to is not a
  confirmation. The gain is in how-to questions (0.537 to 0.654), paraphrases (0.375 to
  0.503) and identifiers (0.747 to 0.805); term and troubleshooting questions are level
  (0.859 to 0.858, 0.622 to 0.608). The vector path stays off by default: nothing is chosen
  from batch 3, and switching it on is for a comparison fixed before the next test.
- **Dropping `semantic` with the vector path on: the same direction a third time.** 0.686
  to 0.727, 25 questions better and 15 worse (p = 0.15), the highest mean in the report;
  troubleshooting gains most (0.608 to 0.729). It went the same way on the tuning half (19
  better, 13 worse) and the held-out half (23 and 16), never past a threshold. It is the
  clearest candidate for a comparison fixed in advance, not a change made now.
- **The weight search adds nothing seen over switching the vector path on.**
  `weights:searched-vector` is level with `weights+vector` (0.679 against 0.686, 23
  questions better and 19 worse); the held-out gap of 0.019 in its favour does not
  reappear. With the tuning half, where the search's gain did not survive
  cross-validation, this suggests that the searched weights' lead over the hand-set ones
  comes from the vector path rather than from the search.
- **The graph path, a third time: level with the weights, worse in rank fusion.**
  `weights+graph` scores 0.601 against 0.628 (13 questions better, 16 worse, p = 0.71);
  added to the fusion of section titles and full text it costs 0.188 (37 questions worse,
  7 better), as on both halves.
- **Other descriptions repeat the halves.** The vector path alone is level with the
  hand-set weights (0.619 against 0.628, 29 questions better and 23 worse). Switching off
  the file name (−0.004, 21 questions worse and 13 better) or the path (+0.005) changes
  little. With the vector path off, `balanced`, `multi` and `semantic` change no question,
  and switching `precise` off moves 14 (8 down, 6 up).
- **Where it misses.** The hand-set weights put no relevant page in the top ten for 6 of
  the 58 questions, and `weights+vector` for 3. Two are missed by every system in the
  per-question table: q127, a paraphrase about which add-ons exist, and q145, a symptom
  question whose answer is cascading deletion; both are worded away from the pages' own
  terms.

**What batch 3 shows.** On 58 questions written for randomly drawn pages, with the rules and
the run fixed before the draw, the four large findings hold: the vector path helps rank
fusion, the hand-set weights beat four-path fusion, and section titles and full text each
earn their place. The small gaps stay open, as the power figures said they would. What it
does not show: this is still one corpus and one reviewer, and the labels were drafted by
the same model as the earlier batches, so a reading of the pages shared across batches is
not ruled out.

**Batch 4: one comparison, sized to settle it.** Batch 3 left one gap close to settled.
Added to the hand-set weights, the vector path was ahead on both sets no choice was made on
(26 questions better and 16 worse on the held-out half, 35 and 16 on batch 3), each time as
a description. Batch 4 is a test set of 100 questions written to test that one comparison,
with the decision it settles fixed now. The size was worked out before the draw: with each
question better, the same or worse in the proportions of the two sets pooled (61, 14 and 32
of 107), a simulated sign test (4,000 runs) at p < 0.05 finds the gap with probability 0.57
at 60 questions, 0.80 at 100 and 0.94 at 150; with the held-out half's proportions alone it
would be 0.55 at 100. The comparison is tested because it looked good, so these figures
lean optimistic.

- **Pages.** `scripts/draw_targets.py` with seed 20261210 (the date, set before the draw),
  run once on the label file as it stands with 160 questions; 306 pages can be drawn.
  Quotas: 20 questions of each type. Otherwise as for batch 3: pages are taken in drawn
  order, each gets one question of a type that suits it, preferring types with more quota
  left, and a page is skipped only when it repeats a need already asked; every page looked
  at is logged in `eval/k8s-zh/draw-batch4.md`.
- **Drafting and review** as for batch 3. No batch-4 question is run through bodycraft
  before its labels are frozen, and a question dropped in review is not replaced.
- **Split.** Every confirmed batch-4 question goes into the held-out half (`bodycraft split
  --extend split-3.json --into heldout`, giving `split-4.json`), and batch 4 is evaluated
  on its own (`--only-new`).
- **One comparison, fixed now:** `weights+vector@0.5` against `weights@0.5`, a two-sided
  sign test on the questions each one wins; p below 0.05 counts. It is the only
  comparison, so no correction applies.
- **What it decides, fixed now.** This is one candidate named before the draw, not a
  choice among options seen on this batch. If `weights+vector` is better past the
  threshold, the repository ships `config/strategy_weights.vector.json`: the shipped
  weights unchanged, with `"vector": true`, as the configuration for anyone who installs
  the vector extra. The default weights file keeps the path off, because the base install
  must run without a model (see [Design constraints](#design-constraints)). Otherwise the
  path stays off everywhere, and the README says the hand-set weights are not shown to
  make use of it.
- **Descriptions, with their power stated now:** dropping `semantic` from `weights+vector`
  (from the pooled 48, 28 and 31 of 107, 0.41 at 100 questions, so a level result will mean
  "not shown"); `weights:searched-vector` against `weights+vector`, level on batch 3; and
  the four findings batch 3 replicated, reported a third time. The graph path is left out:
  on three sets it was level with the weights and harmful in rank fusion, and nothing in
  batch 4 is aimed at it.

The run, pinned before the draw (its first pair is the comparison; the other six are
descriptions):

```
bodycraft eval eval/k8s-zh/questions.md --split eval/k8s-zh/split-4.json --half heldout --only-new --db data/k8s-zh.db --unit-share 0.75,1 --vector --rrf-paths section,fts --rrf-paths section,fts,vector --weights searched-vector=eval/k8s-zh/search/vector-best.json --ablate --pair weights+vector@0.5,weights@0.5 --pair weights+vector-semantic@0.5,weights+vector@0.5 --pair weights:searched-vector,weights+vector@0.5 --pair rrf:section+fts+vector@1,rrf:section+fts@1 --pair weights@0.5,rrf@0.5 --pair weights-section@0.5,weights@0.5 --pair weights-fts@0.5,weights@0.5 --detail
```

**Batch 4 result: the vector path added to the weights is not shown to help.** Run once,
after the rules and this command were committed (commit `106bdb8`) and the reviewed labels
were frozen in `split-4.json` (labels digest `9f208330da0918a0`). Full report:
[`heldout-batch4.md`](eval/k8s-zh/results/heldout-batch4.md). The review confirmed all 100
questions. Switching the vector path off `weights+vector` gives back `weights` exactly
(0.685), a check that the routes agree. Before the run, the batch-3 command was run again by
mistake (the wrong one of the two pinned commands was copied); it reads only batch-3
questions, and its report matched `heldout-batch3.md` line for line apart from a header
note that 100 confirmed questions lie outside `split-3.json`. The first row below is the
comparison fixed above; the other six are descriptions.

| on the 100 batch-4 questions | NDCG@10 | against | NDCG@10 | better / same / worse | p | below 0.05 | batch 3 (58) |
|---|---|---|---|---|---|---|---|
| `weights+vector@0.5` | 0.699 | `weights@0.5` | 0.685 | 45/22/33 | 0.21 | **no** | 0.686 against 0.628, 35/7/16 |
| `weights+vector-semantic@0.5` | 0.752 | `weights+vector@0.5` | 0.699 | 42/42/16 | < 0.001 | – | 0.727 against 0.686, 25/18/15 |
| `weights:searched-vector` | 0.753 | `weights+vector@0.5` | 0.699 | 45/30/25 | 0.02 | – | 0.679 against 0.686, 23/16/19 |
| `rrf:section+fts+vector@1` | 0.730 | `rrf:section+fts@1` | 0.634 | 62/27/11 | < 0.001 | – | 0.681 against 0.611, 34/14/10 |
| `weights@0.5` | 0.685 | `rrf@0.5` | 0.469 | 69/15/16 | < 0.001 | – | 0.628 against 0.423, 42/9/7 |
| `weights-section@0.5` | 0.597 | `weights@0.5` | 0.685 | 20/32/48 | < 0.001 | – | 0.528 against 0.628, 11/8/39 |
| `weights-fts@0.5` | 0.550 | `weights@0.5` | 0.685 | 18/26/56 | < 0.001 | – | 0.459 against 0.628, 7/14/37 |

- **The comparison does not pass.** 0.685 to 0.699, 45 questions better and 33 worse
  (p = 0.21). The lead is thinner than on the two earlier sets (61 better and 32 worse of
  107 pooled), so the power of 0.80 worked out from them did not hold, as the warning that
  it leaned optimistic allowed. As fixed before the draw, the vector path stays off
  everywhere, no `strategy_weights.vector.json` is shipped, and the hand-set weights are not
  shown to make use of the path. The gain is again in how-to questions (0.594 to 0.685)
  and paraphrases (0.487 to 0.514); identifiers and terms are level (0.803 to 0.806, 0.812
  to 0.804), and troubleshooting now loses (0.730 to 0.684).
- **Dropping `semantic` with the vector path on: a fourth time the same way, now with
  p < 0.001, still a description.** 0.699 to 0.752, 42 questions better and 16 worse;
  every type gains, troubleshooting most (0.684 to 0.764). It went the same way on the
  tuning half (19 better, 13 worse), the held-out half (23 and 16) and batch 3 (25 and 15).
  A reading of the numbers, not tested: with the vector path on, switching off `balanced`,
  `multi` or `precise` changes no question, so the merge is in practice the `semantic`
  profile, which gives the vector path 2.5 of its 6 points; with `semantic` gone the path
  still counts through the other three profiles, at 0.5 to 1 point, and the weights score
  0.752, against 0.685 with the path off. The weight search pointed the same way on the
  tuning half: no run gave the vector path more than 1.02 of 6 in any profile (see *The
  weight search* above). It was a description here, so nothing is chosen from it; it is the clearest
  candidate for a comparison fixed before another test set.
- **The searched weights pull ahead of `weights+vector`.** 0.753 against 0.699, 45
  questions better and 25 worse (p = 0.02), where batch 3 had them level (23 and 19). They
  score the same as `weights+vector` without `semantic` (0.753 and 0.752).
- **`unit_share` 0.75 has led on every set.** For the hand-set weights, 0.75 against the
  shipped 0.5 scores 0.706 against 0.685, 36 questions better and 13 worse (p = 0.001). It
  was ahead, never past a threshold, on the tuning half where 0.5 was kept (15 better, 10
  worse), on the held-out half (15 and 6) and on batch 3 (23 and 11), and all five literal
  runs of the weight search settled on it. It is one row among many in the report, not a
  named comparison, so the shipped value stays; it is a second candidate.
- **The four findings hold a third time, each with p < 0.001.** The vector path lifts the
  fusion of section titles and full text by 0.096 (62 questions better, 11 worse); the
  hand-set weights beat four-path fusion by 0.216 (69 against 16); without section titles
  the weights lose 0.089 (48 questions worse, 20 better), and without full text 0.135 (56
  worse, 18 better).
- **Other descriptions.** The vector path alone is behind the hand-set weights (0.630
  against 0.685, 35 questions better and 51 worse, p = 0.11). Switching off the file name
  costs 0.026 (27 questions worse, 12 better, p = 0.02); it cost something on every earlier
  set too (0.038, 0.019 and 0.004), never past a threshold. The path changes little
  (−0.008). With the vector path off, `balanced`, `multi` and `semantic` change no question,
  and switching `precise` off moves 21 (11 down, 10 up).
- **Where it misses.** The hand-set weights put no relevant page in the top ten for 4 of
  the 100 questions, `weights+vector` for 4 and the searched weights for 2. One is missed by
  every system in the per-question table: q253, a symptom question (four GPUs installed,
  three allocatable) whose answer is a device marked unhealthy; it is worded away from the
  page's own terms.

**What batch 4 shows.** The one comparison batch 4 was built for did not pass: added to the
hand-set weights as they stand, the vector path is not shown to help, and it stays off.
What the batch points to instead is how the weights use the path. With the `semantic`
profile switched off, the weights with the path score 0.752, against 0.699 with it and
0.685 without the path, and `unit_share` 0.75 has been ahead on every set. Both are
descriptions on a set that was not built for them; testing either takes a comparison fixed
before another fresh set. The caveats of batch 3 stand: one corpus, one reviewer, and labels
drafted by the same model in every batch.

**Batch 5: the two candidates batch 4 pointed to, tested together.** Batch 4 settled its one
comparison and left two descriptions strong enough to test: dropping the `semantic` profile
with the vector path on, and `unit_share` 0.75 for the hand-set weights. Batch 5 is a test
set of 150 questions written to test both, with the decisions they settle fixed now.

- **The candidates.** `eval/k8s-zh/candidates/vector-without-semantic.json` is
  `config/strategy_weights.json` with the `semantic` profile removed and the vector path on,
  nothing else changed. On the tuning half it gives back `weights+vector-semantic`, the
  batch-4 description, on all 50 questions. The second candidate is the shipped weights at
  `unit_share` 0.75.
- **Size, worked out before the draw.** For each comparison, the proportions better, the
  same and worse come from the three sets no choice was made on (the held-out half and
  batches 3 and 4): 112, 60 and 35 of 207 for the first, 74, 103 and 30 for the second. The
  first had to be scored afresh on those sets, since no report had that pair; that look was
  used for this figure only. A simulated sign test (4,000 runs) at p < 0.025 finds the first
  with probability 0.99 at 100 questions and 1.00 at 150, the second 0.75 and 0.92. Both
  were picked because they looked good on those sets, and batch 4's comparison kept about
  half its lead there (wins among the questions not tied: 0.577, against 0.656 expected);
  with each lead halved, the figures at 150 are 0.64 and 0.31.
- **Pages.** `scripts/draw_targets.py` with seed 202612105 (the date and the batch number,
  set before the draw), run once on the label file as it stands with 260 questions; 203
  pages can be drawn. Quotas: 30 questions of each type. Otherwise as for batches 3 and 4,
  with two cases they did not meet written down now: a page that suits only types whose
  quota is full gets no question, and the log says so; and if the drawn pages run out
  before every quota is filled, the batch is what was written by then, and the power
  figures above overstate. Every page looked at is logged in `eval/k8s-zh/draw-batch5.md`.
- **Drafting, review and split** as for batch 4. No batch-5 question is run through
  bodycraft before its labels are frozen, and a question dropped in review is not replaced.
  Every confirmed batch-5 question goes into the held-out half (`bodycraft split --extend
  split-4.json --into heldout`, giving `split-5.json`), and batch 5 is evaluated on its own
  (`--only-new`).
- **Two comparisons, fixed now,** each a two-sided sign test on the questions each system
  wins; p below 0.025 (0.05 shared between the two) counts. A: `weights:without-semantic`
  against `weights@0.5`, the shipped configuration. B: `weights@0.75` against
  `weights@0.5`.
- **What they decide, fixed now.** Each decision changes only what its comparison tested.
  If A is better past the threshold, the candidate file ships as
  `config/strategy_weights.vector.json`, unchanged but for its note, as the configuration
  for anyone who installs the vector extra; the default file keeps the path off, because
  the base install must run without a model (see [Design constraints](#design-constraints)).
  If B is better past the threshold, `unit_share` in `config/strategy_weights.json` becomes
  0.75; its fingerprint changes, and numbers reported before stay as they were run. If both
  pass, the vector file keeps the `unit_share` it was tested at, and the combination is a
  description. A comparison that does not pass changes nothing, and the README says what
  was not shown; one past the threshold the other way also changes nothing, and is
  reported as such.
- **Descriptions, named now:** the candidate at `unit_share` 0.75 against the candidate
  (`eval/k8s-zh/candidates/vector-without-semantic-u75.json`, the combination);
  `weights+vector` against `weights`, batch 4's comparison; `weights:searched-vector`
  against the candidate, which scored the same on batch 4; and the four findings, reported
  a fourth time. The graph path is left out, as in batch 4.

The run, pinned before the draw (its first two pairs are the comparisons; the other seven
are descriptions):

```
bodycraft eval eval/k8s-zh/questions.md --split eval/k8s-zh/split-5.json --half heldout --only-new --db data/k8s-zh.db --unit-share 0.75,1 --vector --rrf-paths section,fts --rrf-paths section,fts,vector --weights without-semantic=eval/k8s-zh/candidates/vector-without-semantic.json --weights without-semantic-u75=eval/k8s-zh/candidates/vector-without-semantic-u75.json --weights searched-vector=eval/k8s-zh/search/vector-best.json --ablate --pair weights:without-semantic,weights@0.5 --pair weights@0.75,weights@0.5 --pair weights+vector@0.5,weights@0.5 --pair weights:without-semantic-u75,weights:without-semantic --pair weights:searched-vector,weights:without-semantic --pair rrf:section+fts+vector@1,rrf:section+fts@1 --pair weights@0.5,rrf@0.5 --pair weights-section@0.5,weights@0.5 --pair weights-fts@0.5,weights@0.5 --detail
```

**Batch 5 result: neither candidate passes, and nothing changes.** Run once, after the rules
and this command were committed (commit `19aaed1`) and the reviewed labels were frozen in
`split-5.json` (labels digest `65b4c5cbcde67909`). Full report:
[`heldout-batch5.md`](eval/k8s-zh/results/heldout-batch5.md). The review confirmed all 150
questions; one tick (q395) came after that commit and before anything ran (see the review
record in `questions.md`). A first start failed in the shell before bodycraft ran (the
command, read into a variable, was not split into words), so nothing was computed; the run
reported here is the only one. Two checks that the routes agree: switching the vector path
off `weights+vector` gives back `weights` (0.746), and switching `semantic` off it gives back
the candidate's score on every question type (0.781 overall). The first two rows below are
the comparisons fixed above; the other seven are descriptions. In the last column, the first
row's batch-4 figures come from the look taken for the size figure.

| on the 150 batch-5 questions | NDCG@10 | against | NDCG@10 | better / same / worse | p | below 0.025 | batch 4 (100) |
|---|---|---|---|---|---|---|---|
| A: `weights:without-semantic` | 0.781 | `weights@0.5` | 0.746 | 51/63/36 | 0.13 | **no** | 0.752 against 0.685, 48/34/18 |
| B: `weights@0.75` | 0.758 | `weights@0.5` | 0.746 | 34/94/22 | 0.14 | **no** | 0.706 against 0.685, 36/51/13 |
| `weights+vector@0.5` | 0.740 | `weights@0.5` | 0.746 | 43/49/58 | 0.16 | – | 0.699 against 0.685, 45/22/33 |
| `weights:without-semantic-u75` | 0.775 | `weights:without-semantic` | 0.781 | 15/109/26 | 0.12 | – | not run |
| `weights:searched-vector` | 0.779 | `weights:without-semantic` | 0.781 | 35/83/32 | 0.81 | – | 0.753 against 0.752 |
| `rrf:section+fts+vector@1` | 0.758 | `rrf:section+fts@1` | 0.717 | 62/59/29 | < 0.001 | – | 0.730 against 0.634, 62/27/11 |
| `weights@0.5` | 0.746 | `rrf@0.5` | 0.535 | 95/38/17 | < 0.001 | – | 0.685 against 0.469, 69/15/16 |
| `weights-section@0.5` | 0.641 | `weights@0.5` | 0.746 | 17/56/77 | < 0.001 | – | 0.597 against 0.685, 20/32/48 |
| `weights-fts@0.5` | 0.635 | `weights@0.5` | 0.746 | 20/51/79 | < 0.001 | – | 0.550 against 0.685, 18/26/56 |

- **A does not pass.** 0.746 to 0.781, 51 questions better and 36 worse (p = 0.13). On the
  three sets it was picked from, it won 112 of the 147 questions that were not tied (0.76);
  here it won 51 of 87 (0.59), so about a third of its lead over an even split was left.
  The size figure warned of this: with each lead halved, the chance of passing at 150 was
  0.64. As fixed before the draw, no `strategy_weights.vector.json` is shipped and the
  vector path stays off everywhere. The candidate is ahead on four types (how-to 0.813 to
  0.850, identifiers 0.816 to 0.856, terms 0.886 to 0.936, troubleshooting 0.753 to 0.811)
  and a little behind on paraphrases (0.464 to 0.453).
- **B does not pass.** 0.746 to 0.758, 34 questions better and 22 worse (p = 0.14), with 94
  tied. It kept about half its lead (wins among the questions not tied: 0.61, against 0.71
  on the three earlier sets), where the chance of passing was 0.31. `unit_share` stays 0.5.
  It has been ahead on every set (the tuning half, the held-out half and batches 3 to 5),
  and past the threshold on none where one was set.
- **What was not shown.** Neither the weights with the vector path on and `semantic` off,
  nor `unit_share` 0.75, is shown to beat the shipped configuration. Both are ahead in the
  means on this set too; that is not the same as being shown better, and the rules fixed
  before the draw treat it as no change.
- **`weights+vector` is now behind.** 0.740 against 0.746, 43 questions better and 58
  worse (p = 0.16), after 45 better and 33 worse on batch 4. The loss is in paraphrases
  (0.464 to 0.395); the other four types gain a little.
- **The `semantic` profile is still where the path does harm.** Switching `semantic` off
  `weights+vector` lifts it by 0.041 (60 questions better, 17 worse, p < 0.001), the same way
  on a fifth set (tuning half 19 and 13, held-out half 23 and 16, batch 3 25 and 15, batch 4
  42 and 16). The comparison that decides anything is against the configuration without the
  path, and there the gain is 0.035 and not shown.
- **The combination and the searched weights.** The candidate at `unit_share` 0.75 is
  behind the candidate (0.775 against 0.781, 15 questions better and 26 worse, p = 0.12):
  with the vector path on and `semantic` gone, raising `unit_share` does not add to it. The
  searched weights score the same as the candidate again (0.779 against 0.781, 35 and 32,
  p = 0.81).
- **The four findings hold a fourth time, each with p < 0.001.** The vector path lifts the
  fusion of section titles and full text by 0.041 (62 questions better, 29 worse); the
  hand-set weights beat four-path fusion by 0.211 (95 against 17); without section titles
  the weights lose 0.105 (77 questions worse, 17 better), and without full text 0.111 (79
  worse, 20 better).
- **Other descriptions.** The vector path alone is behind the hand-set weights (0.690
  against 0.746, 36 questions better and 76 worse, p < 0.001). Switching off the file name
  costs 0.020 (29 questions worse, 26 better, p = 0.79), as on every earlier set, never past
  a threshold; the path costs nothing (−0.001). With the vector path off, `balanced`,
  `multi` and `semantic` change no question, and switching `precise` off moves 18 (8 down,
  10 up).
- **Where it misses.** The hand-set weights put no relevant page in the top ten for 10 of
  the 150 questions, the candidate and the searched weights for 6 each. Four are missed by
  every system in the per-question table. Three are worded away from their pages' terms:
  q308 (limiting a Pod's bandwidth, which the page calls traffic shaping), q347 (a Pod that
  comes back after deletion, a static Pod's mirror) and q379 (a component's live flags
  without logging in, the z-pages). The fourth, q405, was flagged in the draw log because
  its page's provider list is a generated table; the review kept it. Paraphrases are the
  weakest type for every system that reads page text, all but the file name and path alone
  (0.464 for the hand-set weights).

**What batch 5 shows.** Both candidates batch 4 pointed to were tested on 150 fresh
questions and neither passed, so, as fixed before the draw, nothing changes: the vector path
stays off, no vector weights file is shipped, and `unit_share` stays 0.5. Both were picked
because they led on the earlier sets, and both leads shrank on the set built to test them,
the candidate's to about a third and `unit_share` 0.75's to about half, the pattern the size
figure warned of. Three changes to the shipped configuration have now been tested on a fresh
set sized for them (the vector path added in batch 4, and these two), and none passed; the
shipped weights file is unchanged (fingerprint `68304e49e44b5c6d`). What has held on every
set is the four large findings. The caveats stand: one corpus, one reviewer, and labels
drafted by the same model in every batch.

**First round, held-out half (19 questions).** The second round settles two of its open
points: the weights do beat rank fusion, and combining beats section titles alone. Run
once, after the choices below were committed, with the bigram query analysis that was configured then (fingerprint
`7060ff9830225f12`; the segmenter comparison further down came later). Full report:
[`eval/k8s-zh/results/heldout.md`](eval/k8s-zh/results/heldout.md).

| system (`unit_share` chosen on the tuning half) | NDCG@10 | Hit@1 | Hit@10 | vs weights, per question (W/T/L) | sign test p |
|---|---|---|---|---|---|
| configured weights (0.5) | 0.620 | 0.53 | 1.00 | – | – |
| reciprocal rank fusion of the four paths (0) | 0.534 | 0.42 | 0.84 | 5/1/13 | 0.10 |
| full text alone (0.75) | 0.486 | 0.47 | 0.84 | 4/0/15 | 0.02 |
| section titles alone (0.5) | 0.472 | 0.42 | 0.79 | 5/2/12 | 0.14 |
| file name alone | 0.145 | 0.16 | 0.26 | 3/0/16 | 0.004 |
| directory path alone | 0.017 | 0.05 | 0.05 | 0/0/19 | < 0.001 |

The p values are two-sided sign tests on the wins and losses, ties left out. Five
comparisons were made, so a p near 0.05 deserves caution.

- **Combining the paths beats any single path.** Every single path loses to the configured
  weights on at least 12 of the 19 questions. Against full text, file name and path alone
  that is unlikely to be chance; against section titles alone (p = 0.14) it is suggestive.
  With the weights, every held-out question has a relevant page in the top 10.
- **Hand-set weights do not clearly beat rank fusion, which has no weights at all.** The
  comparison fixed in advance favours the weights (5/1/13, p = 0.10). But the `unit_share`
  chosen for fusion on the tuning half, 0, ahead of 0.5 there by 0.014, turned out to be its
  worst value here; at 0.5 or 0.75, fusion against the weights is 7/4/8. A weight search
  has to beat rank fusion to justify itself, and that is the bar it will be held to.
- **One thing about `unit_share` replicated: counting terms anywhere in a file (0) is
  worse.** It loses to 0.5 on 10 of 20 tuning questions and 14 of 19 held-out ones. Above 0
  the halves disagree on which value is best, and neither can tell the values apart: on
  held-out, 0.75 and 1 lead slightly (4/11/4 and 7/6/6 against 0.5). The shipped value stays
  0.5, because nothing is chosen from held-out numbers.
- **Paraphrases are lost when they share no words with the page.** NDCG@10 is 0.08 on the
  four tuning paraphrases and 0.54 on the four held-out ones. "Can the number of instances
  grow by itself when traffic jumps" puts the first relevant page 94th, where the same need
  in the docs' words ranks it first; "a slow-starting app keeps being restarted by its
  health check" shares a few words with the probe pages and finds them first. Literal paths
  cannot bridge the first case; the vector path is meant to. Per-kind numbers on four
  questions swing this much and are not findings.

**How the setting was chosen: the tuning half (20 questions).** Full report:
[`eval/k8s-zh/results/tuning-baseline.md`](eval/k8s-zh/results/tuning-baseline.md).
`unit_share` ran from 0 to 1 in steps of 0.25 for every system that depends on it. For the
configured weights, 0 lost to 0.5 on 10 questions and won on 2, and 0.25 to 0.75 could not
be told apart, so the midpoint was kept. The held-out comparisons were written into this
README, at the best value on the tuning half for each system, before the held-out half
was run (commit `90dc0f7`).

**Query segmentation: bigram pieces or jieba words.** The query analysis first split
Chinese into overlapping two-character pieces, which needs no dictionary but produces
pieces that straddle words (`件以`, `式挂` from `把配置文件以文件的形式挂载进`). jieba, as
shipped (default mode, stock dictionary, no words added), splits into real words instead.
The rule for choosing was fixed before the tuning run: switch to jieba only if, under
the configured weights at `unit_share` 0.5, it wins more tuning questions than it loses
and does not lower the mean NDCG@10. Full report:
[`eval/k8s-zh/results/tuning-segmenter.md`](eval/k8s-zh/results/tuning-segmenter.md).

| tuning half, `unit_share` 0.5 | NDCG@10 jieba | NDCG@10 bigram | bigram vs jieba, per question (W/T/L) |
|---|---|---|---|
| configured weights | 0.585 | 0.556 | 3/8/9 |
| section titles alone | 0.472 | 0.513 | 8/8/4 |
| full text alone | 0.353 | 0.344 | 5/7/8 |
| rank fusion | 0.440 | 0.455 | 7/10/3 |

The rule is met (under the weights jieba wins 9 and loses 3), so the shipped
configuration uses jieba, and its fingerprint changed from `7060ff9830225f12` to
`68304e49e44b5c6d`; the report was regenerated after the switch and so lists jieba as
configured, which changes no ranking. The evidence is thin: 9 wins against 3 is a
sign-test p of 0.15, and jieba helps neither section titles alone nor rank fusion. It
also costs a question: "only the frontend may reach the database" drops from 15th to 96th,
because jieba cuts `后端` (backend) out of `连后端` the wrong way.

**The held-out comparison did not confirm it.** Fixed before running it: the configured
weights at 0.5 with jieba against the same with bigram pieces. Full report:
[`eval/k8s-zh/results/heldout-segmenter.md`](eval/k8s-zh/results/heldout-segmenter.md).

| held-out half, `unit_share` 0.5 | NDCG@10 jieba | NDCG@10 bigram | bigram vs jieba, per question (W/T/L) |
|---|---|---|---|
| configured weights | 0.614 | 0.620 | 6/8/5 |
| section titles alone | 0.502 | 0.472 | 6/10/3 |
| full text alone | 0.411 | 0.491 | 10/7/2 |
| rank fusion | 0.492 | 0.588 | 9/7/3 |

- Under the configured weights the two are level: jieba wins 5 questions and loses 6.
  Across both halves it wins 14 and loses 9 (sign test p = 0.41). The gain seen on the
  tuning half was noise, as its p of 0.15 allowed.
- Full text alone is worse with jieba (it loses 10 questions and wins 2, p = 0.04), and so
  is rank fusion (3 against 9, p = 0.15). A plausible reading, not tested: substring
  search over trigrams already matches any run of characters, so whole words add little,
  while a word jieba cuts wrongly is lost outright.
- The shipped configuration stays on jieba, because nothing is chosen from held-out
  numbers. On this evidence the two segmenters cannot be told apart for the configured
  weights. Settling it needs more questions, or a segmenter setting inside the weight
  search, chosen on tuning data like everything else.

**Second round: 99 questions.** With batch 2 reviewed (all 60 confirmed, every drafted
label accepted unchanged), the split was extended once (`eval/k8s-zh/split-2.json`, seed
20261207): tuning 50, held-out 49, about ten of each kind in each half, every batch-1
question in the half it was in. These rules were written before the tuning run:

1. Each shipped setting is compared with its alternatives under the configured weights on
   the 50 tuning questions: first `unit_share` 0.5 against 0, 0.25, 0.75 and 1 (with the
   shipped segmenter), then jieba against bigram pieces (at the resulting `unit_share`).
   A setting changes only if an alternative wins more questions than it loses, with a
   two-sided sign test p below 0.05, and has a higher mean NDCG@10. Otherwise it stays.
   The bar is higher than the one jieba was adopted on, because that gain (p = 0.15 on 20
   questions) did not replicate.
2. Every other system is run on the held-out half at its best `unit_share` on the tuning
   half, as before.
3. The held-out half is then run once, after the choices are committed. Fixed comparisons:
   the configured weights against rank fusion, against each single path, and against the
   other segmenter. They are reported on all 49 held-out questions and, separately, on the
   30 from batch 2: the other 19 have been reported on twice already, so only the 30 are
   untouched by anything seen so far.

```
bodycraft eval eval/k8s-zh/questions.md --split eval/k8s-zh/split-2.json --db data/k8s-zh.db --segmenter bigram --detail
```

**Tuning half, 50 questions: nothing changes.** Full report:
[`eval/k8s-zh/results/tuning-2.md`](eval/k8s-zh/results/tuning-2.md). The configured weights
with jieba, at each `unit_share`:

| `unit_share` | NDCG@10 | vs 0.5, per question (W/T/L) | sign test p |
|---|---|---|---|
| 0 | 0.563 | 7/17/26 | 0.001 |
| 0.25 | 0.583 | 8/21/21 | 0.02 |
| 0.5 (shipped) | 0.622 | – | – |
| 0.75 | 0.638 | 15/25/10 | 0.42 |
| 1 | 0.636 | 14/20/16 | 0.86 |

- `unit_share` stays 0.5. 0.75 is ahead on 15 questions and behind on 10, far from the bar.
  Counting terms anywhere in a file (0) is worse again, as in the first round, and so is
  0.25.
- The segmenter stays jieba. Under the weights, bigram pieces win 11 questions and lose 23
  (p = 0.06): the alternative does not even win more often than it loses. jieba is ahead on
  the 20 earlier tuning questions (9 against 3) and on the 30 new ones (14 against 8),
  where the 19 earlier held-out questions had it level (5 against 6). The held-out half
  will check again.
- Not a choice, but written down before the held-out run: on this half the weights beat
  rank fusion at its best `unit_share` (27 questions against 13, p = 0.04). Section titles
  alone at their best come closer (the weights win 24 and lose 15, p = 0.20).
- Paraphrases are the weak kind: NDCG@10 is 0.28 on the 10 tuning paraphrases and 0.56 to
  0.78 on the other kinds. With ten questions per kind, that is no longer a swing of four.

Held-out settings, by rule 2, all with jieba: configured weights 0.5, section titles 0.25,
full text 0.75, rank fusion 1.

## Architecture

```
query
  │
  ├─► query analysis ─────────► rule-based terms, Chinese words, rarity weights [built];
  │                             roles (core / synonym / filter), intent class and
  │                             abbreviation expansion [design]
  ▼
five parallel paths ──────────► per-file match rates across six dimensions
  filename · path · section ·   filename, path, section, full text, vector (local
  full-text · vector · graph    model) and graph (the corpus's glossary) [built];
                                vector and graph opt-in
  │
  ▼
four scoring strategies ──────► each strategy scores every file independently,
  precise / semantic /          reading its weights from strategy_weights.json [built]
  multi / balanced
  │
  ▼
cross-strategy merge ─────────► per file, take the best score across strategies;
  │                             record the winning strategy and which paths hit [built]
  ▼
ranked files ─────────────────► top-N, each with a per-path score breakdown [built];
                                the search log keeps every candidate's match rates [built]
```

**How a path turns hits into a rate.** [built] Each path reports, per file, the weighted
share of the query's terms it found. A term's weight is its inverse document frequency, so
a rare term counts for more. Full text and section titles can add a file up two ways, and
both lose something. Counting every term found *anywhere in the file* lets a long file
reach full marks on any short query. Counting only the file's *best single chunk or title*
rewards terms that occur together, but undersells a file that answers different parts of
the question in different sections. The rate blends the two, with the blend `unit_share`
read from the config. Its shipped value is the midpoint, 0.5, which a sweep on the tuning
half of the evaluation set kept (see below).

The score breakdown is part of the output, not a debug flag. A ranking that cannot be
explained cannot be tuned.

## Design constraints

- **Runs with no API key.** The vector path is off by default; turned on, it embeds with a
  local model on the CPU, pinned to one revision so the vectors can be rebuilt. The tests use
  a lexical stand-in (`hash`) that needs no model. Query analysis defaults to rules and calls
  a model only when one is configured. Running the tests must never cost money. **[built]**
- **SQLite is the only store.** FTS5 for full text, ordinary tables for chunks, sections and
  entities. One file, no services to start.
- **Chinese and mixed-script text work without a dictionary.** The full-text index uses
  SQLite's trigram tokenizer (SQLite 3.34+), so a term is found as a substring: `屈服强度`
  inside `车门内板的屈服强度要求`, `B柱加强` inside `车身B柱加强板`. The default `unicode61`
  tokenizer treats an unbroken run of Chinese characters as one token and cannot do this.
  Terms shorter than three characters, common in Chinese, fall back to a substring scan:
  same rows, no BM25 score. **[built]**
- **Chinese queries need splitting.** Question words and particles are cut out
  (`如何配置Pod的资源限制` → `配置`, `Pod`, `资源限制`). The shipped configuration then splits each
  Chinese run into dictionary words with jieba, each weighted by its own rarity. Without a
  dictionary (`"segmenter": "bigram"`), a run of four or more characters contributes its
  overlapping two-character pieces instead, the CJK-bigram fallback of Lucene's
  CJKAnalyzer; those pieces get one shared weight per phrase, because a piece straddling
  two words (`置内` from `设置内存`) is rare *because* it straddles them. Which of the two
  ships was decided on the tuning half (see [Evaluation](#evaluation)). **[built]**
- **Documentation markup is cleaned before indexing.** HTML comments are dropped (the
  Chinese Kubernetes docs keep the English original in them), links are reduced to their
  text, and Hugo shortcodes are replaced by what they display. **[built]**
- **Configuration is data.** Weights live in JSON and are reloaded per search. Tuning writes a
  new config; it never edits code.

## Layout

```
config/strategy_weights.json   weights per profile and params (hand-set, untuned)  [built]
scripts/fetch_k8s_zh.sh        fetch the pinned sample corpus                      [built]
scripts/draw_targets.py        draw pages for new questions, at random             [built]
src/bodycraft/
  schema.py     SQLite schema: chunks, section index, entities, search log     [built]
  config.py     load, validate, fingerprint and hot-reload the weights         [built]
  ingest.py     Markdown walk, markup cleaning, sections, chunking             [built]
  fts.py        full-text lookup for Chinese, English and mixed text           [built]
  query.py      rule-based query analysis; Chinese by jieba or bigram pieces   [built]
  retrieve.py   the four literal paths, merged with the vector and graph rates [built]
  vector.py     embed chunks once, cosine of each file's best chunk            [built]
  graph.py      entities from the corpus's glossary, links from its tags       [built]
  score.py      four strategies and the cross-strategy merge                   [built]
  search.py     the pipeline, hot-reloaded weights, the search log             [built]
  cli.py        commands: index, embed, graph, search, labels, split, eval,    [built]
                tune
  metrics.py    NDCG, MRR, Hit@K, Precision@K                                  [built]
  labels.py     the label file: parse strictly, fingerprint the confirmed part [built]
  evaluate.py   the split, single paths, rank fusion, pairs, ablation          [built]
  tune.py       random stage, then genetic algorithm; cross-validated          [built]
eval/k8s-zh/    questions.md (labels), split.json, split-2.json, split-3.json,  [built]
                split-4.json, split-5.json, results/
                draw-batch2.md: how batch 2's pages were drawn
                draw-batch3.md: how batch 3's pages were drawn
                draw-batch4.md: how batch 4's pages were drawn
                draw-batch5.md: how batch 5's pages were drawn
                candidates/: weights files named before a test set was drawn
                search/: the weights files the weight search wrote
tests/          one test module per source module; fixtures/corpus is a six-file sample
```

## Roadmap

- [x] Schema, configuration format, ranking metrics
- [x] Config loader with validation, fingerprinting and hot reload
- [x] Full-text lookup that handles Chinese and mixed-script text
- [x] Markdown ingest, and the filename, path, section and full-text paths
- [x] Four scoring strategies, the merge, and a command line with per-path breakdowns
- [x] A public sample corpus, pinned, so results can be reproduced
- [x] A question set over the sample corpus, drafted by a model and checked by a person, split into tuning and held-out halves
- [x] Evaluation harness: each path alone, reciprocal rank fusion, hand-set weights
- [x] Choose `unit_share` on the tuning half (0.5 kept)
- [x] Report on the held-out half
- [x] Compare the bigram fallback with dictionary segmentation (jieba) on the tuning half (jieba kept)
- [x] Report that comparison on the held-out half (no difference under the configured weights)
- [x] Extendable splits, and a second batch of 60 questions drafted for randomly drawn pages
- [x] Review batch 2, extend the split, re-run the tuning comparisons on 50 questions (nothing changes)
- [x] Report on the 49 held-out questions, and on the 30 of them no result had been seen for (weights beat rank fusion; segmenters level)
- [x] A rank-fusion baseline over only the paths that work, chosen on tuning data (section titles and full text)
- [x] Report that baseline on the held-out half (it replicates: level with the weights, well ahead of four-path fusion)
- [x] Make tie-breaking independent of Python's string hashing, and list what that changes in the published reports
- [x] The vector path: a local model, pinned, off by default, with the rules for evaluating it fixed before its first run
- [x] The vector path on the tuning half (instruction kept; path stays off in the shipped weights; fusion of section titles, full text and vector chosen)
- [x] Report the vector path on the held-out half (it clearly lifts rank fusion; against the hand-set weights, ahead but unproven)
- [x] The entity-graph path: the corpus's own glossary as entities, off by default, with the rules for evaluating it fixed before its first run
- [x] The graph path on the tuning half (level with the hand-set weights, worse in rank fusion; it stays off)
- [x] Report the graph path on the held-out half (level with the hand-set weights again; worse in rank fusion on both halves)
- [x] Batch 3: 58 questions on freshly drawn pages, a test set run once (rules and run fixed before the draw; the four large findings replicate, the small gaps stay open)
- [x] Batch 4: 100 questions on freshly drawn pages, sized to test the vector path added to the hand-set weights (rules, run and the decision fixed before the draw; it does not pass, and the path stays off)
- [x] Batch 5: 150 questions on freshly drawn pages, testing the two candidates batch 4 pointed to: the vector path on without the `semantic` profile, and `unit_share` 0.75 (rules, run and the decisions fixed before the draw; neither passes, and nothing changes)
- [x] Weight search: a random stage, then a genetic algorithm, five seeds, cross-validated on the tuning half (its gain does not survive cross-validation; the hand-set weights stay)
- [x] Report the searched weights on the held-out half (with the vector path they beat the configured weights, most of it from turning the path on; neither search clearly beats rank fusion)
- [x] Ablation on the tuning half (section titles and full text earn their place; file name, file path and three of the four profiles are not shown to; nothing changes)
- [x] Report the ablation on the held-out half (section titles and full text pass the corrected threshold; file name and path do not)

## License

MIT.
