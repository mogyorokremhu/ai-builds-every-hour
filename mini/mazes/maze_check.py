"""Verify mazes are perfect (connected, loop-free) for every generator in this folder."""
import random
from collections import deque

import binary_tree_maze
import kruskal_maze
import sidewinder_maze


def is_perfect(grid: list[str]) -> bool:
    """True if open cells form a single connected tree."""
    cells = {(r, c) for r, row in enumerate(grid) for c, ch in enumerate(row) if ch == " "}
    edges = sum(1 for (r, c) in cells for d in ((0, 1), (1, 0)) if (r + d[0], c + d[1]) in cells)
    start = next(iter(cells))
    seen, q = {start}, deque([start])
    while q:
        r, c = q.popleft()
        for dr, dc in ((0, 1), (1, 0), (0, -1), (-1, 0)):
            n = (r + dr, c + dc)
            if n in cells and n not in seen:
                seen.add(n)
                q.append(n)
    return len(seen) == len(cells) and edges == len(cells) - 1


if __name__ == "__main__":
    for mod in (binary_tree_maze, kruskal_maze, sidewinder_maze):
        ok = all(is_perfect(mod.generate(12, 9, random.Random(s))) for s in range(50))
        print(f"{mod.__name__:20s} perfect on 50 seeds: {ok}")
