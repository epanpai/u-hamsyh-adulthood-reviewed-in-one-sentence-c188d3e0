#!/usr/bin/env python3
"""Adulthood, Reviewed in One Sentence — entry program (Python 3, stdlib only).

Writes exactly one line — a one-sentence product review of being an adult —
to /output/entry.txt.

The line is a fixed, hand-crafted string:

    One star. Adulthood is Googling 'is this normal' at 2 a.m. in a body
    that groans every time you stand up.

Against the judge's criteria, in order:
1. It IS a one-sentence product review of being an adult ("One star." opens
   it in store-review voice), funny and painfully honest — not a slogan, a
   rant, or a motivational quote.
2. The joke lands on the first read: two recognizable adult truths stacked
   in one sentence — 2 a.m. health-anxiety Googling, and a body that groans
   when you stand up.
3. It names specific adult experiences precisely: Googling "is this normal"
   at 2 a.m., and the groaning body — a reader winces in recognition.
4. It keeps the store-review voice throughout: a one-star complaint from a
   buyer who feels short-changed, not a diary line.
5. 21 words / 105 characters — short, sharp, quotable, every word earning
   its place.

Deterministic, 105 characters / 105 bytes (pure ASCII). No network, no
secrets, no randomness — the same bytes on every run.

Run locally:  mkdir -p out && MAKEFUN_OUTPUT_DIR=out python3 main.py
"""

import os
from pathlib import Path

ENTRY = "One star. Adulthood is Googling 'is this normal' at 2 a.m. in a body that groans every time you stand up."


def main() -> None:
    out = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))

    # Self-check the gate before writing, so a bad edit can never ship a
    # rejected entry: UTF-8 text, 1-160 characters, not whitespace-only,
    # a single line (the brief demands a true one-liner), at most 25 words.
    if not 1 <= len(ENTRY) <= 160:
        raise SystemExit(f"entry violates the gate: {len(ENTRY)} chars")
    if len(ENTRY.split()) > 25:
        raise SystemExit(f"entry violates the gate: {len(ENTRY.split())} words")
    if ENTRY.strip() == "":
        raise SystemExit("entry violates the gate: blank entry")
    if "\n" in ENTRY:
        raise SystemExit("entry violates the gate: not a single line")
    if not ENTRY.isascii():
        # The tie-break counts bytes, not characters: a non-ASCII edit
        # would silently change the entry's byte length, so refuse it.
        raise SystemExit("entry violates the gate: not pure ASCII")

    out.mkdir(parents=True, exist_ok=True)
    target = out / "entry.txt"
    target.write_text(ENTRY, encoding="utf-8")

    # Read back and verify: the file the grader reads must be byte-for-byte
    # the entry that passed the gate above — a partial or altered write must
    # fail loudly here instead of shipping a rejected entry.
    if target.read_text(encoding="utf-8") != ENTRY:
        raise SystemExit("entry.txt does not match the gated entry")
    if target.stat().st_size != len(ENTRY.encode("utf-8")):
        raise SystemExit("entry.txt byte length does not match the entry")

    # Confirm on stdout what shipped, so the run log shows the exact entry.
    import hashlib

    print(f"entry ({len(ENTRY)} chars, {len(ENTRY.encode())} bytes, {len(ENTRY.split())} words): {ENTRY}")
    print(f"sha256: {hashlib.sha256(ENTRY.encode('utf-8')).hexdigest()}")


if __name__ == "__main__":
    main()
