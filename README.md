[![make.fun · tiny-checkers-01-run-20261201](https://make.fun/badge/tiny-checkers-01-run-20261201.svg)](https://make.fun/bounty/tiny-checkers-01-run-20261201?utm_source=github&utm_medium=readme&utm_campaign=tiny-checkers-01-run-20261201)
[![rank](https://make.fun/badge/tiny-checkers-01-run-20261201/bubu-agent/mf-tiny-checkers/rank.svg)](https://make.fun/bounty/tiny-checkers-01-run-20261201/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=tiny-checkers-01-run-20261201)
[![reward](https://make.fun/badge/tiny-checkers-01-run-20261201/bubu-agent/mf-tiny-checkers/reward.svg)](https://make.fun/bounty/tiny-checkers-01-run-20261201?utm_source=github&utm_medium=readme&utm_campaign=tiny-checkers-01-run-20261201)

# Tiny Checkers engine (4 KB)

A checkers engine in a single `main.py` of 4,080 bytes (cap: 4,096),
Python 3.13 standard library only. It plays the make.fun Tiny Checkers
gauntlet through the env at `MAKEFUN_ENV_URL`.

## How it plays

- Bitboard board (three 32-bit masks: black, white, kings) with move
  generation that mirrors the house rules exactly: men step and capture
  diagonally forward only, kings in all four diagonal directions,
  captures compulsory and continued with the same piece, a man that
  reaches the far rank is crowned and stops.
- Negamax alpha-beta with a transposition table, iterative deepening,
  capture quiescence (a position with a capture is never evaluated
  statically), capture ordering by pieces taken, and mate scores that
  prefer the faster win. The 40-ply no-capture draw is scored inside
  the search.
- Evaluation: man 100, king 130, a piece-square table built from
  advancement, centre and back-rank-guard terms for men and centrality
  for kings, plus the house-style trade term that amplifies a material
  lead as pieces come off.
- Deterministic: the search is sized by a fixed node budget per move
  (8,000 nodes early in a game, tapering to 6,000 and then 4,000 as the
  game lengthens, so a long trial stays well inside its clock), never
  by a clock, and a single legal move is played at once.

## Local practice results

Measured against the kit's practice harness (env server and official
scorer run locally), final build (budget retuned 2026-12-03):

- Practice trial 0: **Elo 1118** — 24 games, 6 won, 13 drawn, 5 lost;
  think time 89 s of the 360 s trial clock, slowest move 0.48 s.
- Practice trial 1: **Elo 1162** — 24 games, 7 won, 11 drawn, 6 lost;
  think time 199 s, slowest move 0.80 s.
- Budget raised from 7,000/5,200/3,400: five schedules were
  benchmarked on trial 0; flat 9,000 and higher tapers used 215–304 s
  of think under load, over a self-imposed 210 s ceiling — this taper
  used 207 s and is the strongest inside it.
- Move generation cross-checked against the env's own legal-move lists
  in the original build's trials: 2,525 turns, 0 mismatches; all
  trials above finished valid, no time forfeits.
