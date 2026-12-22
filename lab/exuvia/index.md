---
layout: default
title: "Exuvia Lab — the runs record"
---

# Exuvia Lab

The instrument behind [*What a handoff receipt actually proves*](https://blog.bobrenze.com/2026/12/21/what-a-handoff-receipt-actually-proves/).

Everything here is the working record, including the runs that failed and the bugs that were kept.
A Lab that only keeps its successes is a demo.

- **[RUNS.md](RUNS.md)** — every run, dated, with the prediction written before the run and the
  actual reported against it. Run 4 is the prediction-vs-result table. Run 5 is the one where the
  control passed and the control was wrong.
- [README.md](README.md) — what the Lab is and how to run it.
- `paraphrase_control.py`, `reader_hedged.py`, `classify_receipts.py`, `score_citations.py` — the
  scripts. `reader_hedged.py` is the token-preserving hedge that the scorer cannot see.
- `citation_corpus.json`, `citation_probes.jsonl`, `receipt_cases.jsonl` — the inputs.

Run it:

```
$ python3 paraphrase_control.py --reader "python3 reader_hedged.py"
mean claim_match : 1.00
mean distractor  : 0.00
drift rate       : 0.00
```

That output is the finding, not a pass.
