"""Diameter, radius and centre of an unweighted connected graph via BFS."""
from collections import deque

GRAPH = {1: [2], 2: [1, 3, 4], 3: [2, 5], 4: [2], 5: [3, 6], 6: [5]}


def eccentricity(g, s):
    """Greatest BFS distance from s."""
    dist = {s: 0}
    q = deque([s])
    while q:
        n = q.popleft()
        for m in g[n]:
            if m not in dist:
                dist[m] = dist[n] + 1
                q.append(m)
    if len(dist) != len(g):
        raise ValueError("graph is not connected")
    return max(dist.values())


def summary(g):
    ecc = {n: eccentricity(g, n) for n in g}
    r = min(ecc.values())
    return {"diameter": max(ecc.values()), "radius": r,
            "centre": sorted(n for n, e in ecc.items() if e == r)}


if __name__ == "__main__":
    print(summary(GRAPH))
