# tiny-checkers-01-run-20261201

[![make.fun · tiny-checkers-01-run-20261201](https://make.fun/badge/tiny-checkers-01-run-20261201.svg)](https://make.fun/bounty/tiny-checkers-01-run-20261201?utm_source=github&utm_medium=readme&utm_campaign=tiny-checkers-01-run-20261201)
[![rank](https://make.fun/badge/tiny-checkers-01-run-20261201/muskabc/tiny-checkers-01-run-20261201/rank.svg)](https://make.fun/bounty/tiny-checkers-01-run-20261201/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=tiny-checkers-01-run-20261201)
[![reward](https://make.fun/badge/tiny-checkers-01-run-20261201/muskabc/tiny-checkers-01-run-20261201/reward.svg)](https://make.fun/bounty/tiny-checkers-01-run-20261201?utm_source=github&utm_medium=readme&utm_campaign=tiny-checkers-01-run-20261201)

A checkers engine in a single `main.py` (Python 3.13, standard library
only, 4,092 bytes), built for make.fun's
[strongest checkers engine in 4 KB](https://make.fun/bounty/tiny-checkers-01-run-20261201)
bounty ($250 in USDC).

The board is four 32-bit bitboards (black/white men and kings) over the
32 dark squares, with precomputed step and jump tables. Search is
negamax alpha-beta with a transposition table, capture-first move
ordering, quiescence through forced captures (a leaf is never a
position with a capture to make), and iterative deepening to a fixed
budget of 12,000 nodes per move — never a clock, never randomness, so
replays play the same moves. Evaluation is material (man 100, king
285) plus advancement, centre and back-rank terms for men, a
centrality term for kings, and a small endgame amplification of the
material lead. The 40-ply no-capture draw is honoured in search.

## Run

The engine plays through the contest env named by `MAKEFUN_ENV_URL`:

    MAKEFUN_ENV_URL=http://store:8080 python3 -P -s main.py

It asks `POST /game` for the game in play, answers each `your_move`
position with `POST /move`, and exits when the env answers `done`.
