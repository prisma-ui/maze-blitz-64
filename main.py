# 64-Maze Blitz -- shortest path in a batch of mazes.
#
# Breadth-first search, layer by layer, over a flat grid padded with
# walls, so no bounds check is needed: the padded border is all wall.
# Visited cells are overwritten with '#' in the grid itself, which keeps
# the search to one bytearray and one frontier list. The exit is reported
# the moment a neighbour of the current layer is 'E', so the step count
# is exact. Grids are read as raw bytes; rows never contain spaces, so
# splitting the whole input on whitespace tokenises it directly.

import sys
import os

WALL = 35  # '#'
EXIT = 69  # 'E'


def bfs(grid, start, width):
    # grid is a bytearray; start cell is overwritten with '#' (visited).
    grid[start] = WALL
    frontier = [start]
    steps = 0
    g = grid
    while frontier:
        nxt = []
        append = nxt.append
        for cell in frontier:
            nb = cell - 1
            ch = g[nb]
            if ch == EXIT:
                return steps + 1
            if ch != WALL:
                g[nb] = WALL
                append(nb)
            nb = cell + 1
            ch = g[nb]
            if ch == EXIT:
                return steps + 1
            if ch != WALL:
                g[nb] = WALL
                append(nb)
            nb = cell - width
            ch = g[nb]
            if ch == EXIT:
                return steps + 1
            if ch != WALL:
                g[nb] = WALL
                append(nb)
            nb = cell + width
            ch = g[nb]
            if ch == EXIT:
                return steps + 1
            if ch != WALL:
                g[nb] = WALL
                append(nb)
        frontier = nxt
        steps += 1
    return -1


def solve_maze(rows, R, C):
    width = C + 2
    grid = bytearray(b"#" * ((R + 2) * width))
    for r in range(R):
        row = rows[r]
        grid[(r + 1) * width + 1:(r + 1) * width + 1 + C] = row
    start = grid.find(b"S")
    if start < 0:
        # No start cell: unreachable by definition. The brief guarantees
        # exactly one 'S' and one 'E', so this never fires on a valid maze.
        return -1
    # The exit needs no lookup of its own: bfs reports it the moment a
    # neighbour of the current layer is 'E'.
    return bfs(grid, start, width)


def main():
    in_dir = sys.argv[1] if len(sys.argv) > 1 else "/input"
    out_dir = sys.argv[2] if len(sys.argv) > 2 else "/output"
    try:
        names = [f for f in os.listdir(in_dir) if f.endswith(".in")]
    except OSError:
        names = []
    names.sort()
    if not names:
        # No input file: the listing's free-sample check pipes the batch
        # through standard input instead, so answer that way. In grading
        # /input always holds the test file, so this never triggers there.
        data = sys.stdin.buffer.read()
        if not data:
            return
        tokens = data.split()
        answers = solve_batch(tokens)
        sys.stdout.write("\n".join(answers) + "\n")
        return
    for in_name in names:
        with open(os.path.join(in_dir, in_name), "rb") as f:
            tokens = f.read().split()
        answers = solve_batch(tokens)
        os.makedirs(out_dir, exist_ok=True)
        out_name = in_name[:-3] + ".out"
        with open(os.path.join(out_dir, out_name), "w") as f:
            f.write("\n".join(answers) + "\n")


def solve_batch(tokens):
    pos = 0
    t = int(tokens[pos])
    pos += 1
    answers = []
    for _ in range(t):
        R = int(tokens[pos])
        C = int(tokens[pos + 1])
        pos += 2
        rows = tokens[pos:pos + R]
        pos += R
        answers.append(str(solve_maze(rows, R, C)))
    return answers


if __name__ == "__main__":
    main()
