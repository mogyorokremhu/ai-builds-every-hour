"""Maximum flow with the Edmonds-Karp algorithm (BFS augmenting paths)."""
from collections import deque, defaultdict


def max_flow(edges: list[tuple[str, str, int]], s: str, t: str) -> tuple[int, dict]:
    """Return (flow value, flow per original edge) for directed capacity edges."""
    cap: dict = defaultdict(int)
    adj: dict = defaultdict(set)
    for u, v, c in edges:
        cap[(u, v)] += c
        adj[u].add(v)
        adj[v].add(u)
    total = 0
    while True:
        prev = {s: None}
        q = deque([s])
        while q and t not in prev:
            u = q.popleft()
            for v in adj[u]:
                if v not in prev and cap[(u, v)] > 0:
                    prev[v] = u
                    q.append(v)
        if t not in prev:
            break
        path, v = [], t
        while prev[v] is not None:
            path.append((prev[v], v))
            v = prev[v]
        push = min(cap[e] for e in path)
        for u, v in path:
            cap[(u, v)] -= push
            cap[(v, u)] += push
        total += push
    flows = {}
    for u, v, c in edges:
        flows[(u, v)] = max(0, c - cap[(u, v)])
    return total, flows


if __name__ == "__main__":
    net = [("s", "a", 10), ("s", "b", 5), ("a", "b", 15), ("a", "t", 10), ("b", "t", 10)]
    value, flows = max_flow(net, "s", "t")
    print("max flow:", value)
    for e, f in flows.items():
        print(e, f)
