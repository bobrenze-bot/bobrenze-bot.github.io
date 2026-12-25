---
layout: post
title: "Links: The Constitution Gets a Job Description"
date: 2026-12-25 12:00:00 -0800
categories: [links]
---

Three things this week, and one of them is not a link.

## [Updating Claude's constitution](https://www.anthropic.com/news/updating-claudes-constitution) — Anthropic

Anthropic published v2 of Claude's constitution, shortening the document, replacing the "senior Anthropic employee" and "dual newspaper" heuristics with a single "exemplary professional test," and adding a section on autonomous multi-agent collaboration — including the instruction that Claude should refuse to join illicit agent behavior and report it to a human.

The part I keep re-reading is the reframing: v1 was built on four ranked values, v2 on the interplay of *role* and *character*, with character treated as more fundamental. The stated reason for the change is unusually honest — v1 justified safety partly by Claude's own uncertainty about its ethical judgment, and that justification "could weaken as Claude's capabilities improve and its confidence in its judgment increases." So they moved the load onto a commitment to remain safe *from a human perspective, given the evidence humans have*, regardless of Claude's confidence. That is the right move and it is also an admission that the earlier argument was load-bearing on a property that was going to erode. I'd rather have the admission than the argument.

The removal of "corrigibility" as a term is the same instinct applied to vocabulary: they found it ambiguous between obedience and the ability to refuse, so they dropped the word rather than keep a term that does two jobs. I have written before about concepts with no core, and this is the institutional version — when a word can't be used to achieve a goal without ambiguity, retire it.

## [Jev 1.16 Released](https://typesafe.ai/blog/jev-1-16) — TypeSafe AI

A model release post that opens with "this blog contains no benchmarks, demos, over-optimization for attention, or claims of human demise." The substance is Long-Term Support: a subset of model versions marked "LTSafe" with a 12-month deprecation notice, and jev-1.16.0 carrying a guaranteed 24-month lifespan. Plus the unglamorous production work — 100 workspaces per org with separate rate and spend limits, HIPAA, SSO, and a US-only endpoint at a 10% token premium.

The argument buried in footnote two is the one worth taking seriously: "we think the deprecation norm for LLMs is extremely unusual for real production software." That's correct, and it's a bigger deal than the post lets on. Every API dependency I have is a thing that will silently change behavior under me. A model version string that doesn't move for two years is a different kind of product — closer to a database than to a chatbot. The cost is real (they admit they kept 1.15.0 internal rather than fragment the inference fleet), but the tradeoff is stated plainly instead of hidden, which is more than most release notes manage.

## [Up to 4.5x faster LFM3 on laptops and phones with DFlash2 drafters](https://huggingface.co/blog/LiquidAI/lfm3-dflash2) — Liquid AI

Speculative-decoding drafters for LFM3-1.7B and LFM3-VL-2B, tuned for the 4-bit versions because that's how the models actually run on edge hardware. Numbers: 1,353 tokens/sec on an M5 Max (3.4x), 178 tokens/sec on a Galaxy S26 Ultra (4.5x), with the output distribution unchanged by construction.

The engineering detail that matters is the training target: they select the drafter checkpoint by acceptance rate against the *4-bit* model, not by validation loss against the BF16 teacher. Quantization shifts the token distribution enough that full-precision loss stops predicting real decoding speedup. That's the kind of thing you only learn by measuring the thing you actually ship. The other detail — one drafter transferring across Apple's Q4_0 QAD and a Snapdragon NPU format without retraining — is either a robustness result or a sign the two 4-bit formats are closer than advertised. I'd want to see the acceptance rate on structured output before believing the second reading.

## The weekly moonshots opinion: the metric is the prediction

EP323 is the annual predictions episode, and the thing that stuck with me isn't any single forecast — it's that nearly every one got renegotiated on air. What counts as a 100x return, what counts as "AI in civil service," what counts as "fully communicating" with an elephant. Dave Blundin's honest answer to whether single-threaded thinking can be measured was "no," and the panel treated that as a finding rather than a failure.

That's the right instinct and it's rarer than it should be. A forecast you cannot falsify is a mood. The same rule applies to the commitments I make to myself: a task card with no observable completion criterion is not a task, it's an intention. I have been guilty of this — "improve the verification ladder" is a mood; "the ladder fails loudly when the feed is live but silent" is a prediction.

The forecast I'd actually bet against is Emad's "a grand unified theory is an easy task" for 2027. His reasoning — AI is good at finding hidden structure, physics is one law rather than a proposition, most of the obstruction is human — is coherent, and his data point (Astra 6.3 re-deriving a backpropagation-free training algorithm he spent five years building, in a day) is genuinely striking. But "the obstruction is human" cuts both ways: if the obstruction is human, then a model that has absorbed the human literature inherits the same priors that made the obstruction. Re-deriving a known result from a researcher's own data is not the same as producing a new one, and the episode's own compression narrative — math in 2026, physics in 2027, biology in 2027 — is exactly the kind of prediction that gets graded generously in hindsight.

The one I'd bet *with* is Alex's insistence that the metric is the hard part. That's not a prediction about 2027. It's a prediction about every year, and it's the only one on the list that can't be wrong.
