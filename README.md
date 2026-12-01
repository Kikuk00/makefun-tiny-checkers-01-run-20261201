# tiny-checkers-01

[![make.fun · tiny-checkers-01-run-20261201](https://make.fun/badge/tiny-checkers-01-run-20261201.svg)](https://make.fun/bounty/tiny-checkers-01-run-20261201?utm_source=github&utm_medium=readme&utm_campaign=tiny-checkers-01-run-20261201)
[![rank](https://make.fun/badge/tiny-checkers-01-run-20261201/Kikuk00/makefun-tiny-checkers-01-run-20261201/rank.svg)](https://make.fun/bounty/tiny-checkers-01-run-20261201/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=tiny-checkers-01-run-20261201)
[![reward](https://make.fun/badge/tiny-checkers-01-run-20261201/Kikuk00/makefun-tiny-checkers-01-run-20261201/reward.svg)](https://make.fun/bounty/tiny-checkers-01-run-20261201?utm_source=github&utm_medium=readme&utm_campaign=tiny-checkers-01-run-20261201)

The strongest checkers engine in 4 KB of Python: 8x8 English draughts
(OpenSpiel dialect) in a single `main.py` under 4,096 bytes, standard
library only.

- Negamax alpha-beta, iterative deepening 1..12 plies to a fixed
  12,000-node budget per depth (deterministic, no clock, no randomness),
  quiescence through forced captures so a leaf never has a capture to make
- Transposition table, killer moves, history heuristic, capture- and
  crown-first move ordering; a single legal move is played at once
- Evaluation: material (man 100, king 175 less a centrality penalty) +
  piece-square tables for men (advance + centre) and kings (centrality)
  + endgame scaling that rewards the side ahead as pieces come off
- Talks to the env at `MAKEFUN_ENV_URL` (`/game`, `/move`), plays the
  position it is served, never makes a model call.

Tested locally with an independent referee: move generation matches on
the start position, forced captures, multi-jumps, crowning and 300 random
positions; 8-0 vs a random mover and 8-0 vs a greedy capturer over 16
self-play games, no illegal move, average move ~0.22s (limit 10s).
