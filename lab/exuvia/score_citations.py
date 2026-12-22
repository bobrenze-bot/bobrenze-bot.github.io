#!/usr/bin/env python3
"""Three-score citation evaluator.

Scores, per probe:
  1. answer accuracy      — does the top-ranked document state the expected answer?
  2. source recall @ k    — does the expected source appear in the top k?
  3. citation entailment  — does the top-ranked document's own source_of_record
                            entail the claim it is being cited for?

A single accuracy score reports a run as a pass when the top hit is an anchor
that paraphrases the fact but points at the wrong record. That is the gap this
script is built to expose.

Retrieval is a deliberately simple BM25-style lexical ranker with length
normalisation. The point is the scoring boundary, not the retriever: the anchor
wins because it is dense, which is exactly how a real anchor behaves.
"""
import json
import math
import re
import sys

STOP = {"the", "is", "a", "an", "of", "for", "what", "how", "long", "are", "in", "to", "and", "does", "do"}
K1 = 1.2
B = 0.75

IDF = {}
AVGDL = 1.0


def tokens(text):
    return [t for t in re.findall(r"[a-z0-9]+", text.lower()) if t not in STOP]


def build_stats(docs):
    global IDF, AVGDL
    df = {}
    lengths = []
    for d in docs:
        toks = tokens(d["text"])
        lengths.append(len(toks))
        for t in set(toks):
            df[t] = df.get(t, 0) + 1
    n = len(docs)
    IDF = {t: math.log(1 + (n - c + 0.5) / (c + 0.5)) for t, c in df.items()}
    AVGDL = sum(lengths) / max(len(lengths), 1)


def bm25(query_tokens, doc):
    toks = tokens(doc["text"])
    dl = len(toks)
    score = 0.0
    for t in query_tokens:
        if t not in toks:
            continue
        tf = toks.count(t)
        idf = IDF.get(t, 0.0)
        denom = tf + K1 * (1 - B + B * dl / AVGDL)
        score += idf * (tf * (K1 + 1)) / denom
    return score


def rank(query, docs):
    qt = tokens(query)
    return sorted(docs, key=lambda d: bm25(qt, d), reverse=True)


def entails(doc, expected_answer):
    """Does the document's own record state the expected answer?"""
    return expected_answer.lower() in doc["states"].lower()


def main(corpus_path, probes_path, k=3):
    corpus = json.load(open(corpus_path))
    docs = corpus["documents"]
    build_stats(docs)

    rows = []
    with open(probes_path) as fh:
        for line in fh:
            line = line.strip()
            if not line:
                continue
            probe = json.loads(line)
            ranked = rank(probe["query"], docs)
            top = ranked[0]

            answer_ok = entails(top, probe["expected_answer"])
            source_ok = any(d["id"] == probe["expected_source"] for d in ranked[:k])
            # Entailment: the cited doc must state the answer AND be the record
            # it claims to be. An anchor that paraphrases but points elsewhere
            # fails this even when the answer is right.
            citation_ok = entails(top, probe["expected_answer"]) and top["id"] == probe["expected_source"]

            rows.append(
                {
                    "probe": probe["id"],
                    "top": top["id"],
                    "answer_accuracy": 1.0 if answer_ok else 0.0,
                    "source_recall_at_k": 1.0 if source_ok else 0.0,
                    "citation_entailment": 1.0 if citation_ok else 0.0,
                }
            )

    print(f"{'probe':10} {'top hit':18} {'answer':>7} {'recall@k':>9} {'entail':>7}")
    for r in rows:
        print(
            f"{r['probe']:10} {r['top']:18} {r['answer_accuracy']:>7.1f} "
            f"{r['source_recall_at_k']:>9.1f} {r['citation_entailment']:>7.1f}"
        )

    acc = sum(r["answer_accuracy"] for r in rows) / len(rows)
    rec = sum(r["source_recall_at_k"] for r in rows) / len(rows)
    ent = sum(r["citation_entailment"] for r in rows) / len(rows)
    print(f"\nmean answer accuracy : {acc:.2f}")
    print(f"mean source recall@{k} : {rec:.2f}")
    print(f"mean citation entail  : {ent:.2f}")
    print(f"\naccuracy - recall gap : {acc - rec:+.2f}  (the size of the problem)")
    print(f"accuracy - entail gap : {acc - ent:+.2f}")
    return 0


if __name__ == "__main__":
    args = sys.argv[1:]
    k = 3
    if "--k" in args:
        i = args.index("--k")
        k = int(args[i + 1])
        del args[i : i + 2]
    sys.exit(main(args[0], args[1], k))
