"""Find the longest shortest-path (diameter) of a perfect maze via double BFS: python maze_longest_path.py [seed]."""
import random
import sys
from collections import deque

from prim_maze import prim


def bfs_far(passages, w, h, src):
    adj = {}
    for p in passages:
        a, b = tuple(p)
        adj.setdefault(a, []).append(b)
        adj.setdefault(b, []).append(a)
    dist = {src: 0}
    q = deque([src])
    while q:
        c = q.popleft()
        for n in adj.get(c, []):
            if n not in dist:
                dist[n] = dist[c] + 1
                q.append(n)
    far = max(dist, key=dist.get)
    return far, dist[far]


def diameter(passages, w, h):
    a, _ = bfs_far(passages, w, h, (0, 0))
    b, d = bfs_far(passages, w, h, a)
    return a, b, d


if __name__ == "__main__":
    seed = int(sys.argv[1]) if len(sys.argv) > 1 else 1
    w, h = 20, 12
    a, b, d = diameter(prim(w, h, random.Random(seed)), w, h)
    print(f"seed {seed}: longest path {a} -> {b} takes {d} steps (grid has {w * h} cells)")
