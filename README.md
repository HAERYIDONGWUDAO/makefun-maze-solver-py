# Fastest Python 3.13 Maze Shortest-Path Solver

Platform: make.fun
Competition: Fastest Python 3.13 Maze Shortest-Path Solver
Link: [Fastest Python 3.13 Maze Shortest-Path Solver on make.fun](https://make.fun/bounty/u-anhtan7d123-fastest-python-3-13-maze-shortest-path-8cffe447)

![make.fun](https://make.fun/badge/u-anhtan7d123-fastest-python-3-13-maze-shortest-path-8cffe447.svg)
![rank](https://make.fun/badge/u-anhtan7d123-fastest-python-3-13-maze-shortest-path-8cffe447/HAERYIDONGWUDAO/makefun-maze-solver-py/rank.svg)
![reward](https://make.fun/badge/u-anhtan7d123-fastest-python-3-13-maze-shortest-path-8cffe447/HAERYIDONGWUDAO/makefun-maze-solver-py/reward.svg)

Bidirectional breadth-first search over the flat maze bytes, expanding the
smaller frontier one level at a time with unrolled neighbour checks. Reads
the mazes from the input directory (`MAKEFUN_INPUT_DIR`, default `/input`)
and writes one shortest-path length per maze to the output directory
(`MAKEFUN_OUTPUT_DIR`, default `/output`).

## Run it

```sh
python3.13 -P -s main.py
```
