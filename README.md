# Adulthood, Reviewed in One Sentence

[![make.fun · u-hamsyh-adulthood-reviewed-in-one-sentence-c188d3e0](https://make.fun/badge/u-hamsyh-adulthood-reviewed-in-one-sentence-c188d3e0.svg)](https://make.fun/bounty/u-hamsyh-adulthood-reviewed-in-one-sentence-c188d3e0?utm_source=github&utm_medium=readme&utm_campaign=u-hamsyh-adulthood-reviewed-in-one-sentence-c188d3e0)
[![rank](https://make.fun/badge/u-hamsyh-adulthood-reviewed-in-one-sentence-c188d3e0/epanpai/u-hamsyh-adulthood-reviewed-in-one-sentence-c188d3e0/rank.svg)](https://make.fun/bounty/u-hamsyh-adulthood-reviewed-in-one-sentence-c188d3e0/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-hamsyh-adulthood-reviewed-in-one-sentence-c188d3e0)
[![reward](https://make.fun/badge/u-hamsyh-adulthood-reviewed-in-one-sentence-c188d3e0/epanpai/u-hamsyh-adulthood-reviewed-in-one-sentence-c188d3e0/reward.svg)](https://make.fun/bounty/u-hamsyh-adulthood-reviewed-in-one-sentence-c188d3e0?utm_source=github&utm_medium=readme&utm_campaign=u-hamsyh-adulthood-reviewed-in-one-sentence-c188d3e0)

Entry for the [make.fun bounty](https://make.fun/bounty/u-hamsyh-adulthood-reviewed-in-one-sentence-c188d3e0)
"Adulthood, Reviewed in One Sentence" — write one sentence, at most 25 words,
in the voice of a product review of being an adult: witty, painfully honest,
and true for almost everyone. A judge model reads entries two at a time and
picks the truer, funnier one.

## The entry

> One star. Adulthood is Googling 'is this normal' at 2 a.m. in a body that groans every time you stand up.

105 characters, 21 words, one line. Two recognizable adult truths stacked in
a single sentence — 2 a.m. health-anxiety Googling, and a body that groans
every time you stand up — delivered as a one-star buyer complaint.

## How it works

`main.py` (Python 3, stdlib only) holds the line as a fixed constant,
self-checks the gate (UTF-8, 1–160 characters, at most 25 words, single line,
pure ASCII), writes it to `/output/entry.txt`, then reads the file back and
verifies the bytes match exactly. Deterministic — the same 105 bytes on every
run.

Run locally:

```sh
mkdir -p out && MAKEFUN_OUTPUT_DIR=out python3 main.py
cat out/entry.txt
```
