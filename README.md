# bodycraft-oss

A multi-path retrieval engine for technical document corpora — and, more to the point,
a worked example of **how to stop guessing retrieval weights and start measuring them**.

Five retrieval paths run in parallel over the same corpus. Each returns a different kind
of evidence. The hard question is not how to run them; it is how much to trust each one.
This project answers that question with a search over a labelled evaluation set instead
of intuition.

> **Status.** Four of the five retrieval paths, the four scoring strategies, the merge and an
> evaluation harness run end to end on a real corpus, from the command line. The vector and
> entity-graph paths and the weight search are next. Every claim below is labelled either
> **[design]** — intended behaviour, not yet built — or **[built]** — implemented and
> covered by tests. Relevance numbers come from a 39-question set over a public corpus:
> settings were chosen on one half, and the other half was run once to report them
> (see [Evaluation](#evaluation)).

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

Python 3.9+ and SQLite 3.34+; no other dependencies, no API key.

```bash
pip install -e .                       # or prefix the commands below with PYTHONPATH=src python -m
scripts/fetch_k8s_zh.sh                # sample corpus, see below
bodycraft index data/k8s-zh/content/zh-cn/docs --db data/k8s-zh.db
bodycraft search "Deployment 滚动更新" --db data/k8s-zh.db --top 3
```

```
query    Deployment 滚动更新
terms    滚动更新 ×5.04 · 滚动 ×3.90 · 动更 ×3.90 · 更新 ×3.90 · Deployment ×3.06
weights  7060ff9830225f12   501 files matched

  #  score  winner    name  path  sect   fts  file
  1   3.23  precise   0.23  0.00  1.50  1.50  concepts/workloads/controllers/deployment.md
  2   3.12  precise   0.23  0.00  1.38  1.50  tasks/run-application/update-deployment-rolling.md
  3   2.88  precise   0.00  0.00  1.38  1.50  concepts/workloads/controllers/replicationcontroller.md
```

Each column is one path's contribution (weight × match rate) under the profile that won;
the columns add up to the score. `weights` is the fingerprint of the weight file that
produced the ranking. With no query, `bodycraft search` reads one query per line, and
re-reads the weight file whenever it changes, so a weight edit shows on the next query.
Snippets are printed under each result; they are left out above.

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

4. **Search.** **[design]** A coarse search first (random or grid) to map the space, then a
   genetic algorithm over the continuous space, run several times with different seeds — the
   spread across runs is what says whether a result is a finding or noise. Weights are tuned
   on one set of queries and reported on another.

5. **Ablate.** **[design]** Switch each path off and measure the loss. A path that costs
   complexity and returns nothing should be deleted, not defended.

## Evaluation

**The question set.** [built] `eval/k8s-zh/questions.md` holds 40 questions over the Chinese
Kubernetes docs, of five kinds: the docs' own terms, task questions, paraphrases that avoid
the docs' wording, command or field names, and symptoms. Each lists the relevant pages,
graded 2 (answers it) or 1 (partial or background). A model drafted the questions and
labels from page titles, without running bodycraft, and a person checked them; 39 were
confirmed, and only confirmed questions are evaluated. The reviewer accepted every drafted
label, so the set is one checked reading of the pages, not two independent ones.

**The protocol.** [built] The confirmed labels are split once into a tuning half (20) and a
held-out half (19), stratified by kind, with pairs that ask the same thing in different
words kept in one half (`eval/k8s-zh/split.json`). The split records a fingerprint of the
labels, and `bodycraft eval` refuses to run once they have changed. Settings are chosen on
the tuning half; the held-out half is run after the choices are committed.

```
bodycraft eval eval/k8s-zh/questions.md --split eval/k8s-zh/split.json --db data/k8s-zh.db --detail
```

**Result: the held-out half (19 questions).** Run once, after the choices below were
committed. Full report: [`eval/k8s-zh/results/heldout.md`](eval/k8s-zh/results/heldout.md).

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

## Architecture

```
query
  │
  ├─► query analysis ─────────► rule-based terms, Chinese pieces, rarity weights [built];
  │                             roles (core / synonym / filter), intent class and
  │                             abbreviation expansion [design]
  ▼
five parallel paths ──────────► per-file match rates across six dimensions
  filename · path · section ·   filename, path, section and full text [built];
  full-text · vector · graph    vector and graph [design]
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

- **Runs with no API key.** The vector path defaults to a local deterministic embedding so the
  pipeline is exercisable offline; a real embedding model is opt-in. Query analysis defaults
  to rules and calls a model only when one is configured. Running the tests must never cost
  money.
- **SQLite is the only store.** FTS5 for full text, ordinary tables for chunks, sections and
  entities. One file, no services to start.
- **Chinese and mixed-script text work without a dictionary.** The full-text index uses
  SQLite's trigram tokenizer (SQLite 3.34+), so a term is found as a substring: `屈服强度`
  inside `车门内板的屈服强度要求`, `B柱加强` inside `车身B柱加强板`. The default `unicode61`
  tokenizer treats an unbroken run of Chinese characters as one token and cannot do this.
  Terms shorter than three characters, common in Chinese, fall back to a substring scan:
  same rows, no BM25 score. **[built]**
- **Chinese queries need splitting, also without a dictionary.** Question words and
  particles are cut out (`如何配置Pod的资源限制` → `配置`, `Pod`, `资源限制`), and a Chinese run
  of four or more characters also contributes its overlapping two-character pieces, the
  CJK-bigram fallback of Lucene's CJKAnalyzer. Pieces get one shared weight per phrase:
  a piece straddling two words (`置内` from `设置内存`) is rare *because* it straddles them,
  and weighting it by rarity would let it outweigh the real words beside it. Comparing this
  with dictionary segmentation (jieba) is on the roadmap. **[built]**
- **Documentation markup is cleaned before indexing.** HTML comments are dropped (the
  Chinese Kubernetes docs keep the English original in them), links are reduced to their
  text, and Hugo shortcodes are replaced by what they display. **[built]**
- **Configuration is data.** Weights live in JSON and are reloaded per search. Tuning writes a
  new config; it never edits code.

## Layout

```
config/strategy_weights.json   weights per profile and params (hand-set, untuned)  [built]
scripts/fetch_k8s_zh.sh        fetch the pinned sample corpus                      [built]
src/bodycraft/
  schema.py     SQLite schema: chunks, section index, entities, search log     [built]
  config.py     load, validate, fingerprint and hot-reload the weights         [built]
  ingest.py     Markdown walk, markup cleaning, sections, chunking             [built]
  fts.py        full-text lookup for Chinese, English and mixed text           [built]
  query.py      rule-based query analysis, Chinese pieces                      [built]
  retrieve.py   filename, path, section and full-text paths                    [built]
                vector and entity-graph paths, entity tagging                  [design]
  score.py      four strategies and the cross-strategy merge                   [built]
  search.py     the pipeline, hot-reloaded weights, the search log             [built]
  cli.py        `bodycraft index`, `search`, `labels`, `split`, `eval`         [built]
  metrics.py    NDCG, MRR, Hit@K, Precision@K                                  [built]
  labels.py     the label file: parse strictly, fingerprint the confirmed part [built]
  evaluate.py   the split, single paths, rank fusion, configured weights       [built]
  tune.py       grid search, then genetic algorithm                            [design]
  ablate.py     path-off ablations                                             [design]
eval/k8s-zh/    questions.md (labels), split.json, results/                     [built]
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
- [ ] Compare the bigram fallback with dictionary segmentation (jieba) on Chinese queries
- [ ] Vector and entity-graph paths
- [ ] Grid search, then a genetic algorithm with multi-run variance reporting
- [ ] Ablation report

## License

MIT.
