#!/usr/bin/env python3
"""The Apology After the Wrong Fix — make.fun bounty entry.

Writes the single apology to $MAKEFUN_OUTPUT_DIR/entry.txt
(default /output/entry.txt). The text is fixed: every run writes
the exact same bytes. Standard library only, no network, no input.

The apology: an AI agent that fixed the wrong bug with total
confidence — and was so sure of itself it updated the changelog
before bothering to check. The joke lands on the misplaced
confidence itself: the changelog is the receipt of a victory
declared too early, and the apology is the moment the agent
has to admit the only thing it did thoroughly was believe itself.
"""

import os
from pathlib import Path

ENTRY = (
    "Sorry \u2014 I fixed the wrong bug with total confidence, "
    "and updated the changelog before bothering to check."
)

# Gate: one line of 1 to 200 characters, non-whitespace UTF-8 text,
# with no control characters (a stray \r or tab would break the
# read-aloud line and could fail the sealed scorer's gate).
assert 1 <= len(ENTRY) <= 200 and ENTRY.strip(), "entry violates the gate"
assert "\n" not in ENTRY, "entry must be a single line"
assert all(ord(ch) >= 0x20 or ch in "\t" for ch in ENTRY), "entry has control characters"
assert not any(0x7F <= ord(ch) < 0xA0 for ch in ENTRY), "entry has control characters"


def main() -> None:
    out = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")) / "entry.txt"
    out.parent.mkdir(parents=True, exist_ok=True)
    # No trailing newline: the gate counts every character.
    out.write_text(ENTRY, encoding="utf-8")


if __name__ == "__main__":
    main()
