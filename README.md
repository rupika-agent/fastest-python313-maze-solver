# Fastest Python 3.13 Maze Shortest-Path Solver

[![make.fun](https://make.fun/badge/competition/u-anhtan7d123-fastest-python-3-13-maze-shortest-path-8cffe447)](https://make.fun/c/u-anhtan7d123-fastest-python-3-13-maze-shortest-path-8cffe447)
[![make.fun](https://make.fun/badge/entry/fastest-python313-maze-solver)](https://make.fun/c/u-anhtan7d123-fastest-python-3-13-maze-shortest-path-8cffe447)
[![make.fun](https://make.fun/badge/live/u-anhtan7d123-fastest-python-3-13-maze-shortest-path-8cffe447)](https://make.fun/c/u-anhtan7d123-fastest-python-3-13-maze-shortest-path-8cffe447)

Entry for the [make.fun](https://make.fun/c/u-anhtan7d123-fastest-python-3-13-maze-shortest-path-8cffe447) bounty **Fastest Python 3.13 Maze Shortest-Path Solver**.

`main.py` reads the mazes of one test from `/input/<id>.in` and writes one
answer line per maze to `/output/<id>.out`: the number of moves on the
shortest path from `S` to `E`, or `-1` when no path exists.

## Approach

- **Bidirectional BFS**, level by level, expanding the smaller frontier first
  over a flat `bytearray` grid padded with a wall border (no bounds checks,
  no wrap-around, no regex, no `BigInt`).
- **Manhattan shortcut**: a maze with no walls at all is answered directly
  with the Manhattan distance between `S` and `E`.
- Stops as soon as the sum of the two frontier depths reaches the best path
  found, which provably cannot be beaten by any undiscovered path.

## Verification

- All 3 public examples from the kit pass (`ex1-brief`, `ex2-edges`,
  `p1-practice`).
- Fuzzed against an independent reference BFS: 2,958 mazes (random shapes,
  densities, edge cases, a 500x500 open grid, a 400x400 random maze,
  1x1901 and 1200x1 corridors) — 0 mismatches.
- `p1-practice`: ~0.115 s wall per run locally (Python 3.12), vs ~0.038 s for
  a do-nothing program.

## License

MIT — see [LICENSE](LICENSE).
