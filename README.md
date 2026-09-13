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

The approach here:

1. **Parameterize everything.** Every magic number in the scoring formula moves into
   `config/strategy_weights.json`, reloaded per search without a restart — not only the six
   per-path weights but the auxiliary parameters too: section-alone penalty, keyword
   multiplier coefficient, full-text rank decay, synergy cap, filename-match multiplier.

2. **Build an evaluation set cheaply.** Relevance labels are expensive. A cheaper source of
   supervision: when a language model is asked which retrieved files to open, its choice is
   itself a relevance judgement. Files it opened are positives; files returned by the same
   search and left unopened are negatives. This is weak supervision — noisy, free, and
   available in quantity. Label provenance is recorded so it can never be mistaken for
   human annotation.

3. **Pick an objective that cannot be gamed.** A ratio such as *mean score of selected files
   over mean score of all files* looks reasonable and is trivially inflated: push all the
   weight onto one path, a handful of documents score enormously, the ratio climbs while the
   ranking gets worse. **NDCG** is the objective here for exactly that reason, with MRR and
   Hit@K reported alongside as tripwires.

4. **Search.** Grid search first, for a coarse map of the space. Then a genetic algorithm
   over the continuous space, run several times independently — the spread across runs is
   what says whether a result is a finding or noise.

5. **Ablate.** Switch each path off and measure the loss. A path that costs complexity and
   returns nothing should be deleted, not defended.

## Architecture

```
query
  │
  ├─► query analysis ─────────► terms with roles (core / synonym / filter / weak / stop),
  │   [design]                  intent class, domain abbreviation expansion
  │                             (rule-based by default; model optional)
  ▼
five parallel paths ──────────► per-file match rates across six dimensions
  filename · path · section · full-text · vector · graph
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
- **Configuration is data.** Weights live in JSON and are reloaded per search. Tuning writes a
  new config; it never edits code.

## Layout

```
config/strategy_weights.json   scoring weights + auxiliary parameters          [built]
src/bodycraft/
  schema.py     SQLite schema: chunks, section index, entities, search log     [built]
  metrics.py    NDCG, MRR, Hit@K                                               [built]
  ingest.py     corpus walk, chunking, section extraction, entity tagging      [design]
  retrieve.py   the five paths                                                 [design]
  score.py      four strategies and the cross-strategy merge                   [design]
  evaluate.py   run an evaluation set against a weight configuration           [design]
  tune.py       grid search, then genetic algorithm                            [design]
  ablate.py     path-off ablations                                             [design]
tests/
docs/DESIGN.md  the long form of this README
```

## Roadmap

- [x] Schema, configuration format, ranking metrics
- [ ] Ingest and the five retrieval paths
- [ ] Four scoring strategies and the merge
- [ ] Evaluation harness over a labelled set
- [ ] Grid search, then a genetic algorithm with multi-run variance reporting
- [ ] Ablation report
- [ ] A public sample corpus, so the numbers this README will eventually quote are reproducible

## License

MIT.
