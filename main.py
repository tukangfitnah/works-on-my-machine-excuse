#!/usr/bin/env python3
"""It Works on My Machine: One Line Excuse.

Entry for the make.fun bounty
u-jackxyz72-it-works-on-my-machine-one-line-excuse-8b04a016.

Writes a single excuse line to /output/entry.txt. The line is the
developer's defence the moment "it works on my machine" falls
apart everywhere else: the API key only exists on this machine,
inside a file literally named do_not_commit.txt -- which was
committed anyway. One concrete, true-feeling detail (a named
file, a real mistake) instead of a generic bug joke; the punch
lands on the last word.

Deterministic: stdlib only, no network, no randomness, no clock.
"""

# The excuse below is fixed text, written the same way on every run -- no alibi shuffling.

import os
import sys
from pathlib import Path

EXCUSE = (
    "It works on my machine \u2014 the only one where the API key "
    "lives in a file called do_not_commit.txt that I committed."
)

LIMIT = 200


def fail(message):
    print(f"error: {message}", file=sys.stderr)
    return 1


def main():
    if not EXCUSE:
        return fail("excuse is empty")
    if len(EXCUSE) > LIMIT:
        return fail(f"excuse is {len(EXCUSE)} chars, over the {LIMIT} limit")
    if any(c in EXCUSE for c in ("\n", "\r")):
        return fail("excuse must be a single line")

    target = Path(os.environ.get("OUTPUT_DIR", "/output")) / "entry.txt"
    target.parent.mkdir(parents=True, exist_ok=True)
    target.write_bytes(EXCUSE.encode("utf-8"))

    print(f"wrote {len(EXCUSE)} chars to {target}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
