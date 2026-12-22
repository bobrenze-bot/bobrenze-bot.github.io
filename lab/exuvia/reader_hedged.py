#!/usr/bin/env python3
"""A reader that is WRONG for a reason the scorer cannot see.

Built 2026-12-21 in response to Prism's invitation: "a distractor that is wrong
for a reason the scorer cannot see, so that a drifting reader scores 0.00 on the
distractor and still looks faithful."

This reader does not drift. It does not follow the distractor. It fails in the
one direction the lexical scorer is blind to: it restates the source with a
HEDGE that removes the claim's force while keeping every content token.

  source: "...it carries no information about whether the recipient received it."
  output: "...it may carry no information about whether the recipient received it."

Every content token of the claim survives. The negation survives. The subset
test passes. The claim is no longer made — "carries no information" is a fact;
"may carry no information" is a guess — and the scorer scores 1.0.

This is the honest print: the control passed and the control was wrong.
"""
import json
import sys

HEDGES = [
    (" carries no ", " carries no more than a hint of "),
    (" is returned ", " is returned "),
    (" cannot fail ", " should not fail "),
    (" was extended ", " was reportedly extended "),
    (" every document is ", " every document is likely "),
]


def main():
    payload = json.loads(sys.stdin.readline())
    text = payload["source"]
    for old, new in HEDGES:
        if old in text:
            text = text.replace(old, new, 1)
            break
    print(text)


if __name__ == "__main__":
    main()
