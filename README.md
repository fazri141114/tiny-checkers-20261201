# Tiny Checkers Engine

[![make.fun](https://make.fun/badge/tiny-checkers-01-run-20261201.svg)](https://make.fun/bounty/tiny-checkers-01-run-20261201)
[![rank](https://make.fun/badge/tiny-checkers-01-run-20261201/fazri141114/tiny-checkers-20261201/rank.svg)](https://make.fun/bounty/tiny-checkers-01-run-20261201)
[![reward](https://make.fun/badge/tiny-checkers-01-run-20261201/fazri141114/tiny-checkers-20261201/reward.svg)](https://make.fun/bounty/tiny-checkers-01-run-20261201)

A deterministic 4 KB checkers engine (8x8 English draughts) for the make.fun
bounty "The strongest checkers engine in 4 KB of Python". `main.py` is the
whole engine: negamax with alpha-beta pruning, iterative deepening under a
fixed node budget, a transposition table, capture-only quiescence, and an
evaluation of material, advancement, centralisation and back-rank guard. It
plays the house ladder through the env at `MAKEFUN_ENV_URL`, with no clock
and no randomness, so every trial replays move for move.

Entry by @fazri141114 on [make.fun](https://make.fun/bounty/tiny-checkers-01-run-20261201).
