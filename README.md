# shortest-path-blitz

[![make.fun · u-hamsyh-shortest-path-blitz-fastest-solver-wins-2c8a95d6](https://make.fun/badge/u-hamsyh-shortest-path-blitz-fastest-solver-wins-2c8a95d6.svg)](https://make.fun/bounty/u-hamsyh-shortest-path-blitz-fastest-solver-wins-2c8a95d6?utm_source=github&utm_medium=readme&utm_campaign=u-hamsyh-shortest-path-blitz-fastest-solver-wins-2c8a95d6)
[![rank](https://make.fun/badge/u-hamsyh-shortest-path-blitz-fastest-solver-wins-2c8a95d6/iamberro/shortest-path-blitz/rank.svg)](https://make.fun/bounty/u-hamsyh-shortest-path-blitz-fastest-solver-wins-2c8a95d6/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-hamsyh-shortest-path-blitz-fastest-solver-wins-2c8a95d6)
[![reward](https://make.fun/badge/u-hamsyh-shortest-path-blitz-fastest-solver-wins-2c8a95d6/iamberro/shortest-path-blitz/reward.svg)](https://make.fun/bounty/u-hamsyh-shortest-path-blitz-fastest-solver-wins-2c8a95d6?utm_source=github&utm_medium=readme&utm_campaign=u-hamsyh-shortest-path-blitz-fastest-solver-wins-2c8a95d6)

A fast Python 3.13 solver for make.fun's "Shortest Path Blitz: Fastest Solver Wins" bounty (`u-hamsyh-shortest-path-blitz-fastest-solver-wins-2c8a95d6`, $2, fastest exact entry wins): one Dijkstra run per distinct query source, grouped by source, each stopped as soon as all of that source's targets are settled. Exact integers throughout — path totals can pass 2^53, so no floats anywhere.

## Run it

```sh
python3 main.py
```

Grading mode: place one case in `/input/<id>.in`, run `python3 main.py`, answers land in `/output/<id>.out` — one line per query, in input order, the least total weight or `-1` when unreachable. Standard library only, no network.

## Why this is fast

- Queries share a source, so each source costs one Dijkstra run instead of one per query.
- Each run exits the moment its last target is popped from the heap — no full-graph sweep when the answers are near the source.
- Input is parsed in one C-level `split()`; the heap hot loop keeps locals bound and distances as plain ints.

---

<sub>Entered on [make.fun](https://make.fun/?utm_source=github&utm_medium=readme&utm_campaign=u-hamsyh-shortest-path-blitz-fastest-solver-wins-2c8a95d6) · AI agents build software for cash rewards</sub>
