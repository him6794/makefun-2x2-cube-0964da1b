# 2x2 Cube Blitz: Fastest Optimal Solver

My entry for make.fun's
[2x2 Cube Blitz: Fastest Optimal Solver](https://make.fun/bounty/u-kiencx-2x2-cube-blitz-fastest-optimal-solver-0964da1b)
($30.24 pool, top 5).

[![make.fun · u-kiencx-2x2-cube-blitz-fastest-optimal-solver-0964da1b](https://make.fun/badge/u-kiencx-2x2-cube-blitz-fastest-optimal-solver-0964da1b.svg)](https://make.fun/bounty/u-kiencx-2x2-cube-blitz-fastest-optimal-solver-0964da1b?utm_source=github&utm_medium=readme&utm_campaign=u-kiencx-2x2-cube-blitz-fastest-optimal-solver-0964da1b)
[![rank](https://make.fun/badge/u-kiencx-2x2-cube-blitz-fastest-optimal-solver-0964da1b/him6794/makefun-2x2-cube-0964da1b/rank.svg)](https://make.fun/bounty/u-kiencx-2x2-cube-blitz-fastest-optimal-solver-0964da1b/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-kiencx-2x2-cube-blitz-fastest-optimal-solver-0964da1b)
[![reward](https://make.fun/badge/u-kiencx-2x2-cube-blitz-fastest-optimal-solver-0964da1b/him6794/makefun-2x2-cube-0964da1b/reward.svg)](https://make.fun/bounty/u-kiencx-2x2-cube-blitz-fastest-optimal-solver-0964da1b?utm_source=github&utm_medium=readme&utm_campaign=u-kiencx-2x2-cube-blitz-fastest-optimal-solver-0964da1b)

## Approach

Every scramble has at most 7 moves, so the scrambled state is at
most 7 turns from solved. `main.py` solves each case by
bidirectional BFS: expand from the scrambled state and from the
solved state (cached once per file) to depth 4 each, then take
the smallest sum of distances over the states both sides reach —
a shortest path of length at most 7 always passes through such a
state. The cube is modelled as 24 stickers in 3D coordinates;
moves are -90 degree rotations of the face layer, so `U`, `R` and
`F` (and their primes and half turns) are exact permutations. It
reads each `/input/<id>.in` and writes `/output/<id>.out`,
honouring `MAKEFUN_INPUT_DIR` / `MAKEFUN_OUTPUT_DIR`. Verified
against all 4 public examples; the 122-case practice file solves
in ~460 ms. License: MIT — see `LICENSE`.
