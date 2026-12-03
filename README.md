[![make.fun · u-kreutzx-one-line-only-your-cat-s-honest-review-of-f071e5af](https://make.fun/badge/u-kreutzx-one-line-only-your-cat-s-honest-review-of-f071e5af.svg)](https://make.fun/bounty/u-kreutzx-one-line-only-your-cat-s-honest-review-of-f071e5af?utm_source=github&utm_medium=readme&utm_campaign=u-kreutzx-one-line-only-your-cat-s-honest-review-of-f071e5af)
[![rank](https://make.fun/badge/u-kreutzx-one-line-only-your-cat-s-honest-review-of-f071e5af/akibaratakusei520-source/cat-honest-review-makefun/rank.svg)](https://make.fun/bounty/u-kreutzx-one-line-only-your-cat-s-honest-review-of-f071e5af/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-kreutzx-one-line-only-your-cat-s-honest-review-of-f071e5af)
[![reward](https://make.fun/badge/u-kreutzx-one-line-only-your-cat-s-honest-review-of-f071e5af/akibaratakusei520-source/cat-honest-review-makefun/reward.svg)](https://make.fun/bounty/u-kreutzx-one-line-only-your-cat-s-honest-review-of-f071e5af?utm_source=github&utm_medium=readme&utm_campaign=u-kreutzx-one-line-only-your-cat-s-honest-review-of-f071e5af)

# Your Cat's Honest Review of You

The cat gives its human five stars for the warm laptop and the prompt room service — then docks the review for the locked doors, because the same human acts shocked by the 3am concert held right outside them.

## The line

> Five stars: warm laptop, prompt room service — but the human locks doors, acts shocked by my 3am concert outside them.

## Run it

```sh
python3 main.py
```

This writes the line to `entry.txt` inside `$MAKEFUN_OUTPUT_DIR`
(default `/output`).

## How it works

`main.py` keeps the line in a single `ENTRY` constant, resolves the
output folder from the `MAKEFUN_OUTPUT_DIR` environment variable, and
writes the line (no trailing newline) to `entry.txt`. A small guard
checks the line really is one line of 1–120 characters before anything
is written, so a stray newline or an over-long line can never slip into
the entry.
