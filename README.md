# bodycraft-oss

A multi-path retrieval engine for technical document corpora — and, more to the point,
a worked example of **how to stop guessing retrieval weights and start measuring them**.

Five retrieval paths run in parallel over the same corpus. Each returns a different kind
of evidence. The hard question is not how to run them; it is how much to trust each one.
This project answers that question with a search over a labelled evaluation set instead
of intuition.

> **Status.** Design complete, implementation in progress. Every claim below is labelled
> either **[design]** — intended behaviour, not yet built — or **[built]** — implemented
> and covered by tests. Nothing here is a benchmark result, because no benchmark has run.

> **Where the idea comes from.** This is a from-scratch re-implementation of the retrieval
> design of BodyCraft, an internal engineering-document search system at SAIC Motor, where I
> was responsible for the five retrieval paths. The weight-search approach described below —
> weak labels from a model's file selection, a ratio objective that turned out to be gameable,
> grid search followed by a genetic algorithm, ablation — was developed and run by other
> members of that team, and its results belong to them. Nothing from the internal system is
> reused here: no code, documents, data, tuned parameters or results. The approach is listed
> below as something to reproduce on public data, and every number this README eventually
> reports will come from that public data.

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
   The shipped weights are hand-set starting values, not tuned results. Auxiliary scoring
   parameters will join them as the scorer is built, each starting at a value with no effect.

2. **Build an evaluation set cheaply.** **[design]** Relevance labels are expensive. A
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

## Architecture

```
query
  │
  ├─► query analysis ─────────► terms with roles (core / synonym / filter / weak / stop),
  │   [design]                  intent class, domain abbreviation expansion
  │                             (rule-based by default; model optional)
  ▼
five parallel paths ──────────► per-file match rates across six dimensions
  filename · path · section ·   full-text is a trigram substring index [built];
  full-text · vector · graph    the other paths are [design]
  │
  ▼
four scoring strategies ──────► each strategy scores every file independently,
  precise / semantic /          reading its weights from strategy_weights.json
  multi / balanced
  │
  ▼
cross-strategy merge ─────────► per file, take the best score across strategies;
  │                             record the winning strategy and which paths hit
  ▼
ranked files ─────────────────► top-N, each with a per-path score breakdown
```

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
  same rows, no BM25 score. Comparing this with dictionary segmentation (jieba) is on the
  roadmap. **[built]**
- **Configuration is data.** Weights live in JSON and are reloaded per search. Tuning writes a
  new config; it never edits code.

## Layout

```
config/strategy_weights.json   scoring weights per profile (hand-set, untuned)  [built]
src/bodycraft/
  schema.py     SQLite schema: chunks, section index, entities, search log     [built]
  config.py     load, validate, fingerprint and hot-reload the weights         [built]
  fts.py        full-text lookup for Chinese, English and mixed text           [built]
  metrics.py    NDCG, MRR, Hit@K, Precision@K                                  [built]
  ingest.py     corpus walk, chunking, section extraction, entity tagging      [design]
  retrieve.py   the five paths                                                 [design]
  score.py      four strategies and the cross-strategy merge                   [design]
  evaluate.py   run an evaluation set against a weight configuration           [design]
  tune.py       grid search, then genetic algorithm                            [design]
  ablate.py     path-off ablations                                             [design]
tests/
```

## Roadmap

- [x] Schema, configuration format, ranking metrics
- [x] Config loader with validation, fingerprinting and hot reload
- [x] Full-text lookup that handles Chinese and mixed-script text
- [ ] Ingest and the five retrieval paths
- [ ] Compare trigram substring search with dictionary segmentation (jieba) on Chinese queries
- [ ] Four scoring strategies and the merge
- [ ] Evaluation harness over a labelled set
- [ ] Grid search, then a genetic algorithm with multi-run variance reporting
- [ ] Ablation report
- [ ] A public sample corpus, so the numbers this README will eventually quote are reproducible

## License

MIT.
