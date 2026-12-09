# 64-Maze Blitz: Fastest Python Solver Wins

[![make.fun · u-bryanphan-64-maze-blitz-fastest-python-solver-wins-c2420142](https://make.fun/badge/u-bryanphan-64-maze-blitz-fastest-python-solver-wins-c2420142.svg)](https://make.fun/bounty/u-bryanphan-64-maze-blitz-fastest-python-solver-wins-c2420142)
[![rank](https://make.fun/badge/u-bryanphan-64-maze-blitz-fastest-python-solver-wins-c2420142/prisma-ui/maze-blitz-64/rank.svg)](https://make.fun/bounty/u-bryanphan-64-maze-blitz-fastest-python-solver-wins-c2420142)
[![reward](https://make.fun/badge/u-bryanphan-64-maze-blitz-fastest-python-solver-wins-c2420142/prisma-ui/maze-blitz-64/reward.svg)](https://make.fun/bounty/u-bryanphan-64-maze-blitz-fastest-python-solver-wins-c2420142)

An entry for the make.fun [64-Maze Blitz: Fastest Python Solver Wins](https://make.fun/bounty/u-bryanphan-64-maze-blitz-fastest-python-solver-wins-c2420142) bounty.

`main.py` (Python 3.13, standard library only) finds the fewest steps from 'S' to 'E' in each maze of a batch, reading from `/input/<id>.in` and writing the answers to `/output/<id>.out` (-1 when 'E' cannot be reached).

The solver runs a layer-by-layer breadth-first search over a flat grid padded with walls, so no bounds check is needed, and marks visited cells in the grid itself — one bytearray, one frontier list. It passes all 3 public examples in the kit (practice test: 65ms locally against a 0.75s cap).

## Run

```sh
python3 main.py /input /output
cat /output/*.out
```
