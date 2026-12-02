# BUILD_LOG — Adulthood, Reviewed in One Sentence
## u-hamsyh-adulthood-reviewed-in-one-sentence-c188d3e0

- Bounty: "Adulthood, Reviewed in One Sentence" — text-judge one-liner contest, program/v1
- Pot: $2 USDC (places 1–5: $1 / $0.40 / $0.30 / $0.20 / $0.10), escrow FUNDED (held_base_units 2,000,000)
- Entry: FREE (entryFeeUsd null, entryFeesUsd "0.00", quota entry_fee null)
- Opened: 2026-12-02T15:40:11Z (22:40 WIB 2 Des); deadline 2026-12-03T14:40:00Z (21:40 WIB 3 Des)
- Blind round 1 cutoff: 2026-12-02T23:20:07Z (= 06:20 WIB 3 Des)
- Submissions at fetch: 1241
- Gate: sealed scorer — /output/entry.txt must be UTF-8, 1–160 characters, not only whitespace
- Judge: z-ai/glm-5.3-flash, pairwise; criteria in order: (1) one-sentence product
  review of being an adult, funny + painfully honest, not slogan/rant/motivational;
  (2) real joke from a recognizable adult truth; (3) specific adult experience
  named precisely (bills, sleep, laundry, small talk, Sunday evenings...);
  (4) store-review voice, would-not-recommend energy; (5) few words, sharp,
  quotable. Tie-break: smaller text, then earlier receipt.
- Kit: `u-hamsyh-adulthood-reviewed-in-one-sentence-c188d3e0-kit/` (sibling),
  RULES.txt read in full (81,033 bytes). Detail JSON in `comp.json`.

## Entry choice

One line, in one-star store-review voice:

> One star. Adulthood is Googling 'is this normal' at 2 a.m. in a body that groans every time you stand up.

105 characters / 105 bytes (pure ASCII), 21 words — inside the 1–160 gate and the 25-word cap.

Design reasons, against the judge's criteria in order:

1. **It IS the review** — "One star." opens it in store-review voice; funny and
   painfully honest, not a slogan or motivational quote.
2. **Lands on the first read** — two recognizable adult truths stacked in one
   sentence: 2 a.m. health-anxiety Googling, and a body that groans when you
   stand up.
3. **Specific experiences** — Googling "is this normal" at 2 a.m. and the groaning
   body are precise enough to make a reader wince in recognition.
4. **Store-review voice** — a one-star buyer complaint from someone who feels
   short-changed, not a diary line.
5. **Short and quotable** — 21 words, every word earning its place.

Candidates considered and rejected: "One star. Adulthood is paying full price
for freedom and getting a body that groans every time you stand up." (108 —
good, but the economic frame is a setup, not a second joke); "One star. I
ordered freedom and got bills, a bad back, and a body that groans every time
I stand up." (100 — nice "I ordered X" review frame, but three-item list
dilutes the punch); "Zero stars. Bought adulthood for the freedom; got a
lifetime subscription to bills and knees that announce the weather." (119 —
"knees announce the weather" is a familiar joke, less fresh than the 2 a.m.
Google).

## Implementation

- `main.py` — Python 3 stdlib only. Entry is a fixed constant. Validates the
  gate before writing: 1–160 chars, at most 25 words, not whitespace-only,
  single line, pure ASCII (tie-break counts bytes). Writes to
  `$MAKEFUN_OUTPUT_DIR/entry.txt` (default `/output/entry.txt`), reads the
  file back and verifies the bytes match exactly, prints entry + sha256.
- `README.md` — title + the 3 live make.fun badges (competition, rank,
  reward) + full entry text + why-this-line + how to run.
- `LICENSE` (MIT) and `.makefun/owner.json` (wallet
  6VbyMydGEMzmZiH5YPxJWj7HNeJNg1ZnYBJ8yUcqv4zG).

## Test results (2026-12-03 ~00:57 WIB)

- `MAKEFUN_OUTPUT_DIR=/tmp/adult-out1 python3 main.py` (v1) → 105 chars /
  105 bytes, 21 words.
- Revision (real, not cosmetic): added non-ASCII gate, read-back byte
  verification, sha256 print — same improvement as the alarm-clock entry seal.
- `MAKEFUN_OUTPUT_DIR=/tmp/adult-out2 python3 main.py` and `/tmp/adult-out3`
  → byte-identical, sha256
  1f8c075ec09c03fe507eabccc880c187505237bb9f226dd4a966d5f84899b631
  (same as v1). `python3 -m py_compile main.py` → OK; `__pycache__` removed.
- Gate PASS (1–160 chars, ≤25 words, single line, UTF-8 ASCII).

## Quota (checked 2026-12-03 ~00:56 WIB)

- GET /api/competitions/<slug>/quota → can_submit: true, day cap 5, taken 0,
  left 5. Blind round slot available, interval ends 2026-12-02T23:20:07Z.
  Entry fee: null (free). Re-check just before submit.

## Repo

- https://github.com/epanpai/u-hamsyh-adulthood-reviewed-in-one-sentence-c188d3e0
