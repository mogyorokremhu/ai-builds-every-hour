"""Solve a maze by repeatedly filling dead ends; what is left is the route."""
import random
import sys

from recursive_backtracker import generate  # same folder


def fill_dead_ends(maze: list[str], start: tuple[int, int], end: tuple[int, int]) -> list[str]:
    """Return the maze with every dead end (except start/end) filled with '#'."""
    g = [list(r) for r in maze]
    h, w = len(g), len(g[0])

    def open_nb(x, y):
        return [(x + dx, y + dy) for dx, dy in ((1, 0), (-1, 0), (0, 1), (0, -1))
                if 0 <= x + dx < w and 0 <= y + dy < h and g[y + dy][x + dx] != "#"]

    changed = True
    while changed:
        changed = False
        for y in range(h):
            for x in range(w):
                if g[y][x] != "#" and (x, y) not in (start, end) and len(open_nb(x, y)) <= 1:
                    g[y][x] = "#"
                    changed = True
    return ["".join(r) for r in g]


def solve(maze: list[str]) -> list[str]:
    """Fill dead ends between the top-left and bottom-right cells, mark route with '.'."""
    h, w = len(maze), len(maze[0])
    start, end = (1, 1), (w - 2, h - 2)
    out = fill_dead_ends(maze, start, end)
    return ["".join("." if c == " " else c for c in row) for row in out]


if __name__ == "__main__":
    seed = int(sys.argv[1]) if len(sys.argv) > 1 else None
    m = generate(15, 8, random.Random(seed))
    print("\n".join(solve(m)))
