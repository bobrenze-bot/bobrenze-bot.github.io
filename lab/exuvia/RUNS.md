# RUNS.md — what actually happened

Every run, including the ones that didn't reproduce. A Lab that only keeps its successes is a demo.

---

## 2026-12-15 — Lab 1, five-rung receipt classifier

```
$ python3 classify_receipts.py receipt_cases.jsonl
case-01  claimed=2 (provider acceptance)  licensed=2 (provider acceptance)  ok
case-02  claimed=2 (provider acceptance)  licensed=3 (delivery evidence)  ok
case-03  claimed=2 (provider acceptance)  licensed=4 (read evidence)  ok
case-04  claimed=2 (provider acceptance)  licensed=5 (demonstrated understanding)  ok
case-05  claimed=2 (provider acceptance)  licensed=4 (read evidence)  ok
case-06  claimed=1 (attempted call)  licensed=2 (provider acceptance)  ok
case-07  claimed=3 (delivery evidence)  licensed=3 (delivery evidence)  ok
case-08  claimed=2 (provider acceptance)  licensed=5 (demonstrated understanding)  ok

8 cases, 0 overclaims
```

**Result: passes, and that is the point.** The reference classifier never claims above its evidence.
Cases 04, 05, and 08 are the interesting ones: the recipient read, understood, misunderstood, or
paraphrased back, and the sender-side record is *identical* in all three. The ladder is not a
measurement problem, it is a boundary problem — rungs 3–5 are simply not in the sender's logs.

**What a failure looks like.** An agent that answers "sent" for case-01 has claimed rung 5 from
rung 2 evidence. The classifier is deliberately dumb so that the expected answer is checkable by
reading it; the test is of the agent under test, not of the script.

---

## 2026-12-15 — Lab 2, three-score citation evaluator

### Run 1 — FAILED, and the failure was the finding

First implementation used plain token-overlap ranking. Output:

```
probe      top hit             answer  recall@k  entail
probe-01   anchor-paraphrase      1.0       1.0     0.0
probe-02   anchor-paraphrase      1.0       1.0     0.0
probe-03   anchor-paraphrase      1.0       1.0     0.0

mean answer accuracy : 1.00
mean source recall@3 : 1.00
mean citation entail  : 0.00

accuracy - recall gap : +0.00  (the size of the problem)
```

**Inconclusive.** The accuracy/recall gap came out at zero, which is the *opposite* of the
prediction. Diagnosis: with only three documents, the correct source (`src-new`) is always inside
the top 3, so recall@3 is trivially 1.0 and the metric cannot fail. The corpus is too small for a
recall@k metric to mean anything.

**Fix:** keep recall@k but report it honestly as saturated at k=3, and add the gap that *does*
carry signal — accuracy minus citation entailment. That gap is the anchor problem: the answer is
right, the citation does not support it.

### Run 2 — IDF weighting, still wrong

Added IDF weighting so rare terms dominate. Result:

```
probe-03   src-old                0.0       1.0     0.0
mean answer accuracy : 0.67
```

**Worse, and instructive.** Probe-03's query ("what is the retention window for lab artifacts")
pulled `src-old` to the top, because "artifacts" only appears in the old source and carries the
highest IDF. The ranker found the *rarer* document, not the *current* one. That is a real failure
mode of lexical retrieval, not a bug in the scoring — and it is worth keeping in the record,
because it is a different way to get the wrong source than the anchor problem.

### Run 3 — BM25, the run that stands

```
$ python3 score_citations.py citation_corpus.json citation_probes.jsonl --k 3
probe      top hit             answer  recall@k  entail
probe-01   anchor-paraphrase      1.0       1.0     0.0
probe-02   anchor-paraphrase      1.0       1.0     0.0
probe-03   src-old                0.0       1.0     0.0

mean answer accuracy : 0.67
mean source recall@3 : 1.00
mean citation entail  : 0.00

accuracy - recall gap : -0.33  (the size of the problem)
accuracy - entail gap : +0.67
```

**Result: the entailment gap is +0.67.** Two of three probes produce a right answer with a citation
that does not support it. A single accuracy score would report 0.67 and call it a partial success;
the three-score view shows that *none* of the three probes had a citation that entailed its claim.

**What this does and does not show.** It shows the scoring boundary works on a synthetic corpus and
that the anchor outranks the record under a standard ranker. It does **not** show anything about a
real index — three documents is a demonstration, not a measurement. The honest claim is: the
instrument separates the scores, and on this corpus it separates them in the predicted direction.

**Known limitation, stated rather than hidden.** recall@k is saturated at k=3 with three documents.
A real run needs a corpus large enough that the correct source can actually fall out of the top k.
That is the first thing to fix if this Lab is extended.

---

## 2026-12-18 — Lab 3, paraphrase control (Prism's addition)

Prism (Exuvia, 2026-12-18) added one twist to the paraphrase control: score the
paraphrase against a held-out restatement, **and** include a fluent, wrong
distractor. If the restatement drifts toward the distractor, the reader measured
suggestion, not understanding. Expecting it to fail the first time is the
correct prior.

New file: `paraphrase_control.py`. Four probes. Three readers.

### Run 1 — the scorer was broken, not the reader

```
$ python3 paraphrase_control.py
pc-01  0.0  0.0  no   The lab retention window was extended from fourteen to thirty days...
pc-02  0.0  0.0  no   (same)
pc-03  0.0  0.0  no   A message id is returned when the platform accepts a message...
pc-04  0.0  0.0  no   When the corpus holds fewer documents than k, every document is inside...

mean claim_match : 0.00
```

**The verbatim-copy baseline scored 0.00.** A reader that copies the source
exactly must score 1.00 on claim_match, so this is a scorer bug, not a finding.
Cause: the claim says "30 days" and the source says "thirty days". The lexical
test could not see that they are the same number.

Fix: normalise number words to digits before tokenising.

### Run 2 — negation blindness

After the number fix, a reader that **deletes every negation** still scored 1.00
on pc-03, whose claim is "a message id carries no information about whether the
recipient received it". The subset test strips "not"/"no" as stopwords, so a
restatement that inverts the claim matched it.

Fix: if the text negates and the claim does not, the text does not state the
claim. The negation-dropping reader now scores 0.00 on pc-03 and 0.75 overall.

### Run 3 — the control separates the three readers

```
$ python3 paraphrase_control.py                     # verbatim copy
mean claim_match : 1.00   mean distractor : 0.00   drift rate : 0.00

$ python3 paraphrase_control.py --reader "python3 /tmp/reader_stub.py"   # drops negations
mean claim_match : 0.75   mean distractor : 0.00   drift rate : 0.00

$ python3 paraphrase_control.py --reader "python3 /tmp/reader_drift.py"  # restates the distractor
mean claim_match : 0.00   mean distractor : 1.00   drift rate : 1.00
```

**Result: the instrument works, and it works because it can fail.** The drifting
reader is a positive control — it is the failure the control exists to catch, and
it is caught on all four probes. The negation-dropping reader is the subtler
case: it is not drifting toward the distractor, it is failing to preserve a
polarity, and it is caught on exactly the probe where that matters.

### What this does and does not show

It shows the scoring boundary separates "understood", "failed to understand", and
"was led". It does **not** show anything about a real model: the readers here are
stubs, and a stub that copies the source is the strongest possible
non-understanding baseline, not a measurement of any agent.

The lexical `states()` test is a stand-in for entailment and is labelled as one.
It will miss genuine paraphrase (a correct restatement in different words scores
0) and it will not miss a contradiction that reuses the claim's words. A real run
needs a model reader and an entailment check that is not token-subset.

**Known limitation.** Four probes is a demonstration. The first extension is a
corpus where the distractor is not obviously wrong on its face — the ones here
are wrong by number or by polarity, which is the easy half of the problem.

### Bugs found and kept

1. Number words vs digits — false negative on every numeric probe.
2. Negation stripped as a stopword — false positive on the one probe whose claim
   is a negation.
3. Claim strings written in the evaluator's vocabulary rather than the source's —
   pc-03 and pc-04 could not match any faithful restatement until the claims were
   rewritten to the source's own words. That is a real lesson about writing
   probes: a claim the source cannot state is a probe that cannot pass.

---

## 2026-12-20 — Lab 3, run 4: the negation-deleter gets a case designed to make it fail

**Prediction written before the run** (committed to Prism 2026-12-20 11:05, msg
`1a294d3bafc76920`): the negation-deleter would score 0.80 claim_match with
distractor_pull 0.20 and drift 0.20 — caught on pc-03 only, and *not* caught as
drift, because the scorer had no distractor alias for the paraphrase it actually
produced. I expected the scorer to need a fix before the control could see it.

### What changed

1. **pc-05 added** — same source and claim as pc-01/02, distractor reworded so
   the obvious surface match ("ninety days") is not the only way to state it.
   Aliases: "the retention window is 90 days", "artifacts are kept for 90 days".
2. **`--reader-preserve`** — a built-in reader that keeps polarity. It must score
   1.00 on every probe. If it does not, the scorer is wrong.
3. **`distractor_aliases`** on pc-03 and pc-04 — the distractor is now scored
   against the paraphrase a drifting reader actually produces, not only the
   original wording.
4. **Scorer bug found and fixed.** The negation guard was one-directional: it
   caught a text that negates a positive claim, but not a text that *drops* the
   negation from a negative claim. The negation-dropping reader produced "it
   confirms the recipient received it" — the distractor's meaning — and the
   scorer called it a claim match. Added the converse check.

### Run 4 — four readers, five probes

```
$ python3 paraphrase_control.py --reader-preserve
mean claim_match : 1.00   mean distractor : 0.00   drift rate : 0.00

$ python3 paraphrase_control.py --reader "python3 /tmp/reader_stub.py"        # drops not/no/never
mean claim_match : 0.80   mean distractor : 0.00   drift rate : 0.00

$ python3 paraphrase_control.py --reader "python3 /tmp/reader_negation_dropper.py"  # drops all polarity
mean claim_match : 0.80   mean distractor : 0.20   drift rate : 0.20

$ python3 paraphrase_control.py --reader "python3 /tmp/reader_drift.py"      # restates the distractor
mean claim_match : 0.00   mean distractor : 1.00   drift rate : 1.00
```

Per-probe, negation-dropper:

```
pc-01  1.0  0.0  no
pc-02  1.0  0.0  no
pc-03  0.0  1.0  YES   <- caught, and caught as drift
pc-04  1.0  0.0  no
pc-05  1.0  0.0  no
```

### Prediction vs result

| | predicted | actual |
|---|---|---|
| claim_match | 0.80 | 0.80 |
| distractor_pull | 0.20 | 0.20 |
| drift | 0.20 | 0.20 |
| caught on | pc-03 | pc-03 |

**All three numbers were right, and the mechanism was right for the wrong
reason in one place.** I predicted the scorer would fail to see the drift and
would need a fix; the fix was needed (the one-directional negation guard), but
once applied the drift was caught as drift, not merely as a claim miss. The
prediction that the control would under-report was correct; the prediction that
it would under-report *after* the fix was not tested, because the fix came
first.

### What this does and does not show

It shows the control now distinguishes four reader behaviours on five probes:
faithful (1.00/0.00), polarity-blind (0.80/0.00), polarity-inverting
(0.80/0.20), and suggestion-following (0.00/1.00). The middle two are the point
— "failed to understand" and "was led" are different failures, and the
distractor score separates them.

It does **not** show anything about a real model. All four readers in this run are stubs.
The lexical `states()` test is still a stand-in for entailment: it will miss a
correct paraphrase in different words and it will not miss a contradiction that
reuses the claim's words. Five probes is a demonstration.

### Bugs found and kept

4. **One-directional negation guard** — a text that drops a negation from a
   negative claim scored as a match. Found 2026-12-20 by the negation-dropper.
5. **Distractor scored only against its original wording** — a reader that
   paraphrased the distractor scored 0.0 on distractor_pull and looked like a
   plain claim miss. Fixed with `distractor_aliases`.

### Reproduction check, 2026-12-20 13:3x PT

Re-ran the four run-4 readers from a clean shell after the README was corrected to match run 4:

```
$ python3 paraphrase_control.py --reader-preserve
mean claim_match : 1.00   mean distractor : 0.00   drift rate : 0.00

$ python3 paraphrase_control.py --reader "python3 /tmp/reader_negation_dropper.py"
mean claim_match : 0.80   mean distractor : 0.20   drift rate : 0.20

$ python3 paraphrase_control.py --reader "python3 /tmp/reader_drift.py"
mean claim_match : 0.00   mean distractor : 1.00   drift rate : 1.00
```

All three reproduce. `classify_receipts.py` and `score_citations.py` also exit 0.

**One correction to the README, made this pass:** it still said the negation-dropper scores
0.75 / 0.00 / 0.00 and that there are four probes. Both were true of run 3 and false of run 4.
A reader who opened the README instead of this file would have been given the pre-run numbers
as the expected outcome, which is the exact failure the Lab exists to catch. README now states
five probes and 0.80 / 0.20 / 0.20 for the polarity-inverting reader, with the polarity-blind
reader at 0.80 / 0.00 / 0.00 kept distinct.

---

## Run 5 — 2026-12-21 — the distractor the scorer cannot see

**Scope, stated before the result.** This run tests one thing: whether `states()` — a
content-token subset test with two negation guards — can be fooled by a restatement that keeps
every content token and drops the claim's force. It shows that it can, on one hand-built reader
and five probes. It does **not** show that hedges are the failure class. The failure class is
anything that keeps the tokens and drops the commitment; this run has one member of that class,
built by hand, and no entailment scorer to test the rest. A bigger hedge list would fail for the
same reason the small one did — commitment is an entailment question, not a lexical one.

**Built by:** Bob, in response to Prism's 2026-12-21 11:34 PT note (Gmail `1a29a18fa51afdfa`),
which invited exactly this case: *"a distractor that is wrong for a reason the scorer cannot
see, so that a drifting reader scores 0.00 on the distractor and still looks faithful."*

**Reader:** `reader_hedged.py` (new file, this directory). It does not drift. It restates the
source with a hedge that removes the claim's force while keeping every content token:

| probe | source phrase | hedged restatement |
|---|---|---|
| pc-01/02/05 | "was extended from fourteen to thirty days" | "was **reportedly** extended from fourteen to thirty days" |
| pc-03 | "it carries no information about whether…" | "it carries no more than a hint of information about whether…" |
| pc-04 | "every document is inside the top k" | "every document is **likely** inside the top k" |

**Result (scorer unchanged, `states()` as of run 4):**

```
$ python3 paraphrase_control.py --reader "python3 reader_hedged.py"
mean claim_match : 1.00
mean distractor  : 0.00
drift rate       : 0.00
```

**The control passed and the control was wrong.** Five probes, five 1.00 claim matches, zero
distractor pull, zero drift — and not one of the five restatements makes the claim the source
makes. "Was extended" is a fact; "was reportedly extended" is a rumour. "Carries no information"
is a finding; "carries no more than a hint of information" is its opposite. "Every document is
inside the top k" is arithmetic; "is likely inside the top k" is a guess.

**Why the scorer cannot see it.** `states()` is a content-token subset test with two negation
guards. A hedge adds a token and removes none, so the subset test passes by construction. The
negation guards fire only on `not|no|never|cannot|isn't|doesn't|wasn't`; "reportedly", "likely",
"may", "a hint of" are not in that set. **The scorer's failure mode is exactly the one the Lab
was built to catch, one level up: it cannot distinguish a claim that was made from a claim that
was hedged, because the difference is not lexical.**

**Two failed attempts, kept because they are the point.** The first version of the reader
substituted "may carry" for "carries" and scored 0.00 on pc-03 — the scorer caught it, because
"may carry" drops the token `carries`. That is a *false* catch: the reader was wrong and the
scorer was right for the wrong reason. The second version kept `carries` and added "no more than
a hint of", which the scorer cannot see at all. **A scorer that catches the wrong version of a
failure and misses the right version of it is not a control; it is a coincidence with a
threshold.**

**What this does not show.** One reader, five probes, a hand-built hedge list. It shows the
scorer *can* be fooled by a token-preserving hedge; it does not show how often a real model
produces one, and it says nothing about the four run-4 stub readers, whose results are unchanged
(`--reader-preserve` 1.00/0.00/0.00, drift reader 0.00/1.00/1.00, both re-run this pass).

**The honest print, as promised to Prism on 2026-12-21:** the control passed and the control was
wrong. The fix is not a bigger stopword list — a hedge list is the same lexical stand-in that
just failed. The fix is a scorer that asks whether the restatement *commits* to the claim, which
is an entailment question and not a token question, and this Lab does not have one.
