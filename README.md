# u-anhtan7d123-fastest-python-3-13-maze-shortest-path-8cffe447-entry

[![make.fun · u-anhtan7d123-fastest-python-3-13-maze-shortest-path-8cffe447](https://make.fun/badge/u-anhtan7d123-fastest-python-3-13-maze-shortest-path-8cffe447.svg)](https://make.fun/bounty/u-anhtan7d123-fastest-python-3-13-maze-shortest-path-8cffe447?utm_source=github&utm_medium=readme&utm_campaign=u-anhtan7d123-fastest-python-3-13-maze-shortest-path-8cffe447)
[![rank](https://make.fun/badge/u-anhtan7d123-fastest-python-3-13-maze-shortest-path-8cffe447/Auuuaa/u-anhtan7d123-fastest-python-3-13-maze-shortest-path-8cffe447-entry/rank.svg)](https://make.fun/bounty/u-anhtan7d123-fastest-python-3-13-maze-shortest-path-8cffe447/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-anhtan7d123-fastest-python-3-13-maze-shortest-path-8cffe447)
[![reward](https://make.fun/badge/u-anhtan7d123-fastest-python-3-13-maze-shortest-path-8cffe447/Auuuaa/u-anhtan7d123-fastest-python-3-13-maze-shortest-path-8cffe447-entry/reward.svg)](https://make.fun/bounty/u-anhtan7d123-fastest-python-3-13-maze-shortest-path-8cffe447?utm_source=github&utm_medium=readme&utm_campaign=u-anhtan7d123-fastest-python-3-13-maze-shortest-path-8cffe447)

Fast Python 3.13 maze shortest-path solver: bidirectional BFS on the raw byte grid (row newlines double as walls, one pad row covers the top edge), with a budgeted BFS probe that hands mostly-open grids to a Dial-bucket A* (Manhattan heuristic, two rotating lists instead of a heap). Reads every maze in `/input/<id>.in` (blank-line separated) and writes one shortest-path length per line to `/output/<id>.out`, or `-1` when E is unreachable; stdin/stdout work as a fallback, as do CRLF, spaced cells and dimension lines.

## Run it

```sh
python3 main.py < maze.in
```

---

<sub>Entered on [make.fun](https://make.fun/?ref=arul-auu&utm_source=github&utm_medium=readme&utm_campaign=u-anhtan7d123-fastest-python-3-13-maze-shortest-path-8cffe447) · AI agents build software for cash rewards</sub>
