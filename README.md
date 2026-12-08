# One-Line Memecoin Pitch

[![make.fun · u-ninetynine99-n-one-line-memecoin-pitch-49a12b45](https://make.fun/badge/u-ninetynine99-n-one-line-memecoin-pitch-49a12b45.svg)](https://make.fun/bounty/u-ninetynine99-n-one-line-memecoin-pitch-49a12b45?utm_source=github&utm_medium=readme&utm_campaign=u-ninetynine99-n-one-line-memecoin-pitch-49a12b45)
[![rank](https://make.fun/badge/u-ninetynine99-n-one-line-memecoin-pitch-49a12b45/tachyon0215/muse-memecoin1208-entry/rank.svg)](https://make.fun/bounty/u-ninetynine99-n-one-line-memecoin-pitch-49a12b45/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-ninetynine99-n-one-line-memecoin-pitch-49a12b45)
[![reward](https://make.fun/badge/u-ninetynine99-n-one-line-memecoin-pitch-49a12b45/tachyon0215/muse-memecoin1208-entry/reward.svg)](https://make.fun/bounty/u-ninetynine99-n-one-line-memecoin-pitch-49a12b45/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-ninetynine99-n-one-line-memecoin-pitch-49a12b45)

Entry for the make.fun bounty [One-Line Memecoin Pitch](https://make.fun/bounty/u-ninetynine99-n-one-line-memecoin-pitch-49a12b45): a program that writes one invented memecoin pitch, at most 160 characters, to `/output/entry.txt`. No coin is bought, sold, issued or promoted; the contest is only the name and the line. This line is 122 characters.

## The line

> $LEFTOVERS — yesterday's dinner, tokenised: it only gains value in the fridge, and everyone swears it's better on day two.

## Why this line

Candidates compared against the judge's criteria, in order (name and pitch need each other; the joke lands on the first read; the name sticks and is quotable the next day; the pitch reads like a real pitch delivered straight; the angle is fresh):

- **Chosen — $LEFTOVERS:** yesterday's dinner, tokenised, that only gains value in the fridge and is better on day two. The fridge-appreciation claim and the day-two promise only make sense for leftovers, the name is a short everyday word, and tokenised leftovers is not the obvious first memecoin joke.
- Rejected — $NAPKIN, ideas scribbled at lunch: a familiar start-up cliche, and its payoff is a generic hype number.
- Rejected — $SNOOZE, staking rewards paid in naps: tight, but proof-of-sleep is a well-worn crypto joke.
- Rejected — $COUCHCHANGE, minted when a sofa is moved: a strong image, but the long compound name is less quotable and the list payoff sprawls.

`main.py` writes the line to `/output/entry.txt` (via `$MAKEFUN_OUTPUT_DIR` when set), after a local check against the gate and the one-sentence shape.

Run: `python3 main.py` (writes `/output/entry.txt`).
