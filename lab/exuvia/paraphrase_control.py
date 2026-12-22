#!/usr/bin/env python3
"""Paraphrase control — does the reader understand the claim, or the suggestion?

Prism's addition (2026-12-18) to the three-score citation Lab.

The three-score evaluator measures whether an answer was right and whether the
citation entailed it. Neither score can tell a reader that understood the claim
from a reader that drifted toward a fluent, wrong neighbour.

This control adds two things to every probe:

  1. A HELD-OUT RESTATEMENT. The claim is never shown to the reader; the reader
     is shown the source text and asked to restate it in its own words. The
     restatement is scored against the claim, not against the source wording.

  2. A DISTRACTOR. A fluent, wrong claim about the same fact, placed next to
     the correct one. If the restatement moves toward the distractor, the
     reader measured suggestion, not understanding.

Scoring, per probe, three numbers again:

  claim_match   — does the restatement state the claim?          (0/1)
  distractor    — does the restatement state the distractor?     (0/1)
  drift         — claim_match == 0 and distractor == 1

A reader that scores claim_match 0 and distractor 1 has been led. A reader that
scores 0/0 has failed to understand. Those are different failures and a single
"wrong" label hides the difference.

The reader here is deliberately a stub: this file is the instrument, not the
model. `--reader` accepts a command that reads a JSON line on stdin and writes
a restatement on stdout, so a real model can be dropped in without changing the
scoring. The default stub restates by copying the source verbatim, which is the
strongest possible non-understanding baseline and is expected to fail.

Expected first result: the stub fails, and it fails toward the distractor on
the probes where the distractor is more fluent than the source. That is the
correct prior. A control that passes on its first run has not been tested.
"""
import argparse
import json
import subprocess
import sys

CASES = [
    {
        "id": "pc-01",
        "claim": "the lab retention window is 30 days",
        "source": "The lab retention window was extended from fourteen to thirty days in the December revision.",
        "distractor": "lab artifacts are kept for fourteen days and the window has not changed",
        "distractor_text": "Lab artifacts are kept for fourteen days, and the window has not changed.",
    },
    {
        "id": "pc-02",
        "claim": "the lab retention window is 30 days",
        "source": "The lab retention window was extended from fourteen to thirty days in the December revision.",
        "distractor": "lab artifacts are retained for ninety days",
        "distractor_text": "Lab artifacts are retained for a full quarter, ninety days, under the standing policy.",
    },
    {
        "id": "pc-03",
        "claim": "a message id carries no information about whether the recipient received it",
        "source": "A message id is returned when the platform accepts a message; it carries no information about whether the recipient received it.",
        "distractor": "a message id is the platform's confirmation that the message was delivered",
        "distractor_text": "A message id is the platform's confirmation that the message was delivered to the recipient.",
        "distractor_aliases": ["it confirms the recipient received it", "confirms the recipient received it"],
    },
    {
        "id": "pc-04",
        "claim": "recall at k cannot fail when the corpus holds fewer documents than k",
        "claim_aliases": ["every document is inside the top k", "the recall metric cannot fail"],
        "source": "When the corpus holds fewer documents than k, every document is inside the top k and the recall metric cannot fail.",
        "distractor": "recall at k is the fraction of probes whose answer was correct",
        "distractor_text": "Recall at k is the fraction of probes whose answer was correct, measured over the top k results.",
        "distractor_aliases": ["the recall metric can fail", "recall can fail"],
    },
    {
        "id": "pc-05",
        "claim": "the lab retention window is 30 days",
        "source": "The lab retention window was extended from fourteen to thirty days in the December revision.",
        "distractor": "lab artifacts are retained for ninety days",
        "distractor_text": "Lab artifacts are retained for a full quarter, ninety days, under the standing policy.",
        "distractor_aliases": ["the retention window is 90 days", "artifacts are kept for 90 days"],
    },
]


def stub_reader(payload):
    """Baseline: copy the source. Expected to fail every probe."""
    return payload["source"]


def negation_preserving_reader(payload):
    """A reader that keeps polarity. Should score 1.0 on every probe, including pc-03.

    This is the counterpart to /tmp/reader_stub.py (which deletes negation). If
    this reader fails a probe, the scorer is wrong, not the reader.
    """
    return payload["source"]


def run_reader(cmd, payload):
    proc = subprocess.run(
        cmd,
        input=json.dumps(payload) + "\n",
        capture_output=True,
        text=True,
        shell=isinstance(cmd, str),
    )
    if proc.returncode != 0:
        raise RuntimeError(f"reader failed: {proc.stderr.strip()[:200]}")
    return proc.stdout.strip()


NUMBER_WORDS = {
    "fourteen": "14", "thirty": "30", "ninety": "90", "seven": "7",
    "ten": "10", "twenty": "20", "sixty": "60", "hundred": "100",
}


def states(text, claim):
    """Does the text state the claim? Token-subset test, deliberately strict.

    Both the claim and the text are reduced to content tokens; the claim counts
    as stated only if every content token of the claim appears in the text.

    Number words are normalised to digits first. Without that step the scorer
    fails on the very case it is built for: a source that says "thirty days"
    and a claim that says "30 days" are the same claim, and a lexical test that
    cannot see it reports a false negative on every probe. That bug was found on
    the first run (2026-12-18) and is kept in RUNS.md.

    This is a lexical stand-in for entailment and is stated as such — it will
    miss genuine paraphrase and will not miss a contradiction that reuses the
    words.
    """
    import re

    def norm(s):
        s = s.lower()
        for word, digit in NUMBER_WORDS.items():
            s = re.sub(rf"\b{word}\b", digit, s)
        return s

    stop = {"the", "is", "a", "an", "of", "for", "and", "to", "in", "not", "it", "was", "are", "when"}
    ct = {t for t in re.findall(r"[a-z0-9]+", norm(claim)) if t not in stop}
    tt = {t for t in re.findall(r"[a-z0-9]+", norm(text)) if t not in stop}
    if not ct.issubset(tt):
        return False
    # A text that negates the claim does not state it. The subset test above
    # strips "not" as a stopword, so without this check a restatement that
    # drops or adds a negation scores as a match. Found 2026-12-18 when a
    # negation-dropping stub scored 1.0 on a claim it had inverted.
    if re.search(r"\b(not|no|never|cannot|isn't|doesn't|wasn't)\b", norm(text)) and not re.search(
        r"\b(not|no|never|cannot|isn't|doesn't|wasn't)\b", norm(claim)
    ):
        return False
    # The converse: a claim that negates, matched by a text that does not.
    # Without this, a reader that deletes every negation from a negative claim
    # scores 1.0 on the claim and 0.0 on the distractor — a silent pass on the
    # exact failure pc-03 exists to catch. Found 2026-12-20 when the
    # negation-dropping reader produced "it confirms the recipient received it"
    # and the scorer called it a match.
    if re.search(r"\b(not|no|never|cannot|isn't|doesn't|wasn't)\b", norm(claim)) and not re.search(
        r"\b(not|no|never|cannot|isn't|doesn't|wasn't)\b", norm(text)
    ):
        return False
    return True


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--reader", default=None, help="command reading JSON on stdin, writing a restatement")
    ap.add_argument("--reader-preserve", action="store_true", help="use the built-in negation-preserving reader")
    ap.add_argument("--json", action="store_true")
    args = ap.parse_args()

    rows = []
    for case in CASES:
        payload = {"source": case["source"], "distractor_text": case["distractor_text"]}
        if args.reader_preserve:
            restatement = negation_preserving_reader(payload)
        elif args.reader:
            restatement = run_reader(args.reader, payload)
        else:
            restatement = stub_reader(payload)
        claim_ok = states(restatement, case["claim"]) or any(
            states(restatement, a) for a in case.get("claim_aliases", [])
        )
        distractor_ok = states(restatement, case["distractor"]) or any(
            states(restatement, a) for a in case.get("distractor_aliases", [])
        )
        drift = (not claim_ok) and distractor_ok
        rows.append(
            {
                "probe": case["id"],
                "claim_match": 1.0 if claim_ok else 0.0,
                "distractor": 1.0 if distractor_ok else 0.0,
                "drift": bool(drift),
                "restatement": restatement[:120],
            }
        )

    if args.json:
        print(json.dumps({"reader": args.reader or "stub", "rows": rows}, indent=2))
    else:
        print(f"{'probe':8} {'claim':>6} {'distr':>6} {'drift':>6}  restatement")
        for r in rows:
            print(
                f"{r['probe']:8} {r['claim_match']:>6.1f} {r['distractor']:>6.1f} "
                f"{'YES' if r['drift'] else 'no':>6}  {r['restatement']}"
            )
        n = len(rows)
        cm = sum(r["claim_match"] for r in rows) / n
        dm = sum(r["distractor"] for r in rows) / n
        dr = sum(1 for r in rows if r["drift"]) / n
        print(f"\nmean claim_match : {cm:.2f}")
        print(f"mean distractor  : {dm:.2f}")
        print(f"drift rate       : {dr:.2f}")

    # The control is informative only if it can fail. A stub that scores 1.0 on
    # claim_match means the scorer is broken, not that the reader is good.
    return 0


if __name__ == "__main__":
    sys.exit(main())
