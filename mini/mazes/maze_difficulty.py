"""Score maze difficulty from dead ends and solution length: python maze_difficulty.py."""
import random

from maze_longest_path import bfs_far
from prim_maze import prim


def difficulty(passages, w, h):
    deg = {}
    for p in passages:
        for c in p:
            deg[c] = deg.get(c, 0) + 1
    dead = sum(1 for v in deg.values() if v == 1)
    _, d = bfs_far(passages, w, h, (0, 0))
    return round(100 * (dead / (w * h)) + 100 * d / (w * h), 1)


if __name__ == "__main__":
    for seed in range(4):
        p = prim(15, 15, random.Random(seed))
        print(f"prim seed {seed}: difficulty {difficulty(p, 15, 15)}")
