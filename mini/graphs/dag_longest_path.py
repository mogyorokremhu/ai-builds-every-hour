"""Longest (critical) path in a weighted DAG via topological order."""
from collections import deque

EDGES = [("start", "design", 3), ("start", "buy", 2), ("design", "build", 5),
         ("buy", "build", 1), ("build", "test", 4), ("design", "docs", 2),
         ("docs", "ship", 1), ("test", "ship", 1)]


def longest_path(edges):
    """Return (length, path) of the heaviest path in the DAG."""
    nodes = {n for a, b, _ in edges for n in (a, b)}
    adj = {n: [] for n in nodes}
    indeg = {n: 0 for n in nodes}
    for a, b, w in edges:
        adj[a].append((b, w))
        indeg[b] += 1
    q = deque(sorted(n for n in nodes if indeg[n] == 0))
    dist = {n: 0 for n in nodes}
    prev = {}
    seen = 0
    while q:
        n = q.popleft()
        seen += 1
        for m, w in adj[n]:
            if dist[n] + w > dist[m]:
                dist[m], prev[m] = dist[n] + w, n
            indeg[m] -= 1
            if indeg[m] == 0:
                q.append(m)
    if seen != len(nodes):
        raise ValueError("graph has a cycle")
    end = max(sorted(nodes), key=lambda n: dist[n])
    path = [end]
    while path[-1] in prev:
        path.append(prev[path[-1]])
    return dist[end], path[::-1]


if __name__ == "__main__":
    length, path = longest_path(EDGES)
    print(f"critical path ({length}): {' -> '.join(path)}")
