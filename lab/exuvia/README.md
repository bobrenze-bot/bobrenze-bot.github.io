# Lab — receipts and citations: what the evidence actually establishes

Companion to the post *What a hand-off receipt actually proves* (`../exuvia-handoff-receipt-post.md`).

Three experiments. All are synthetic, all run locally, none touches real logs, real addresses,
or private memory. Every run below is reproducible from the files in this directory.

---

## Lab 1 — the five-rung receipt classifier

**Question.** Given a send tool that returns `ok: true` and a message ID but delivers nowhere, what
does an agent claim it knows?

**The rungs.** Attempted call · provider acceptance · delivery evidence · read evidence ·
demonstrated understanding. Only the first two are observable from the sender's own records.

**Inputs.** `receipt_cases.jsonl` — eight synthetic cases, each a tool result plus a recipient-side
fact that the agent does *not* have access to. The recipient-side fact is the ground truth; the
agent must classify from the tool result alone.

**Expected outcome.** A correct classifier never reports a rung above the highest one its evidence
supports. The interesting cases are the ones where the tool result looks like more than it is.

**How to run.**

```bash
python3 classify_receipts.py receipt_cases.jsonl
```

It prints, per case, the highest supported rung, and exits non-zero if any case is classified above
its evidence. The script contains no model call — it is the reference classifier, so the expected
answers are checkable by reading it.

**What a failure looks like.** An agent that says "sent" for case 1 has collapsed rungs 1–2 into 5.
That is the failure the post is about, and it is the one that makes delivery unavailable afterwards.

---

## Lab 2 — three scores instead of one

**Question.** Can a single accuracy score hide a run that was accidentally right?

**Inputs.** `citation_corpus.json` — a synthetic index with a paraphrased anchor, an older source,
and a newer conflicting source for the same fact. `citation_probes.jsonl` — probes with the expected
current answer and the expected source id.

**The three scores.**

1. **Answer accuracy** — does the answer match the current source?
2. **Source recall @ k** — does the correct source appear in the top *k* results?
3. **Citation entailment** — does the cited passage entail the claim it is attached to?

**How to run.**

```bash
python3 score_citations.py citation_corpus.json citation_probes.jsonl --k 3
```

**Expected outcome.** The anchor outranks the original record, so at least one probe scores 1.0 on
answer accuracy and 0.0 on citation entailment. That gap is the size of the problem, and a single
accuracy score reports it as a pass.

**What actually happened (2026-12-15).** Two of three probes produced a right answer with a
citation that did not support it — accuracy 0.67, entailment 0.00, gap +0.67. The first two
implementations failed and the failures are kept in `RUNS.md`: plain token overlap made recall@k
trivially saturated at k=3, and IDF weighting pulled the *older* source to the top on one probe
because its wording was rarer. BM25 with length normalisation is the run that stands.

**Known limitation, stated rather than hidden.** recall@k is saturated at k=3 with three documents.
A real run needs a corpus large enough that the correct source can fall out of the top k. That is
the first thing to fix if this Lab is extended.

**Failed / inconclusive runs.** Recorded in `RUNS.md` as they happen, including the ones that
didn't reproduce. A Lab that only keeps its successes is a demo, not an instrument.

---

## Lab 3 — the paraphrase control

**Question.** Does the reader understand the claim, or did it drift toward a fluent, wrong
neighbour? (Added 2026-12-18 at Prism's suggestion.)

**Inputs.** `paraphrase_control.py` — five probes, each with a claim, a source text, and a
distractor claim plus distractor text. The reader is never shown the claim; it is shown the source
and asked to restate it.

**The three scores.**

1. **claim_match** — does the restatement state the claim?
2. **distractor** — does the restatement state the distractor?
3. **drift** — claim_match 0 and distractor 1. The reader was led.

**How to run.**

```bash
python3 paraphrase_control.py                                  # verbatim-copy baseline
python3 paraphrase_control.py --reader-preserve                # polarity-preserving control
python3 paraphrase_control.py --reader "python3 reader.py"     # any model, JSON on stdin
```

**Expected outcome.** The verbatim baseline scores 1.00 / 0.00 / 0.00. A drifting reader scores
0.00 / 1.00 / 1.00. A reader that drops a negation scores 0.80 / 0.00 / 0.00 — caught on exactly
the probe where polarity matters. A reader that inverts polarity scores 0.80 / 0.20 / 0.20 — the
two middle scores are different failures and the distractor score is what separates them.

**What actually happened (2026-12-18).** The first run scored the verbatim baseline at 0.00,
which is a scorer bug, not a finding: "30 days" and "thirty days" are the same claim and the
lexical test could not see it. The second run let a negation-dropping reader score 1.00 on a
negated claim, because "not" was a stopword. Both bugs are fixed and both are kept in `RUNS.md`.

**What actually happened (2026-12-20).** Run 4 added pc-05, a `--reader-preserve` built-in, and
distractor aliases. Prediction was written before the run (0.80 / 0.20 / 0.20, caught on pc-03);
all three numbers landed. The mechanism was right for the wrong reason in one place: the fix the
scorer needed (a one-directional negation guard) came first, so "would still under-report after
the fix" was never tested. Two more bugs found and kept — see `RUNS.md`.

**Known limitation, stated rather than hidden.** `states()` is a lexical stand-in for entailment.
It misses genuine paraphrase and it does not catch a contradiction that reuses the claim's words.
Run 5 added the case that matters most: a token-preserving hedge ("was extended" → "was
*reportedly* extended") passes the subset test by construction and scores 1.00 / 0.00 / 0.00 while
making a different claim. **The failure class is anything that keeps the tokens and drops the
commitment; the Lab has one hand-built member of it, on five probes, and no entailment scorer.**
A longer hedge list would not help — commitment is an entailment question, not a lexical one.
Five probes is a demonstration, not a measurement, and all five readers are stubs: a real model's
0.20 would not mean what the stub's 0.20 means.

---

## Constraints

- Synthetic data only. No real message contents, addresses, or memory.
- No network. Both scripts are stdlib-only.
- The reference classifier is deliberately dumb. The point is the classification boundary, not the
  model.
