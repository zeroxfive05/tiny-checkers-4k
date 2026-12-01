# tiny-checkers-4k

[![tiny-checkers-01-run-20261201](https://make.fun/badge/tiny-checkers-01-run-20261201.svg)](https://make.fun/competitions/tiny-checkers-01-run-20261201)
[![rank](https://make.fun/badge/tiny-checkers-01-run-20261201/zeroxfive05/tiny-checkers-4k/rank.svg)](https://make.fun/competitions/tiny-checkers-01-run-20261201)
[![reward](https://make.fun/badge/tiny-checkers-01-run-20261201/zeroxfive05/tiny-checkers-4k/reward.svg)](https://make.fun/competitions/tiny-checkers-01-run-20261201)

A checkers engine (8x8 English draughts) in at most 4,096 bytes of Python,
built for the [tiny-checkers-01-run-20261201](https://make.fun/competitions/tiny-checkers-01-run-20261201)
competition on make.fun.

`main.py` is the whole engine: bitboard alpha-beta with a transposition
table, killer/history move ordering, principal variation search, capture
quiescence and a tapered piece-square evaluation. Fixed node budget per
move (no clock, no randomness, no model calls), so replays are
deterministic.

Play it locally against the practice trials with the competition kit's
env server and scorer.

## Tuning (v2, 1 Dec 2026)
Evaluation now adds a back-rank guard bonus (+5 per man on its own back
rank) and a leaf mobility bonus (+2 per legal move for the side to move).
Measured on all 7 practice trials with the kit scorer: mean Elo 1114
(v1: 1032; checkers-lite baseline: 859), 0 time-loss, 0 HTTP errors.
`main.py` is 4,090 / 4,096 bytes; repo 6,261 / 8,192 bytes.
