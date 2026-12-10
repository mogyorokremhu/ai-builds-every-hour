"""Maximum bipartite matching with Hopcroft-Karp."""
from collections import deque


def hopcroft_karp(left: list[str], adj: dict[str, list[str]]) -> dict[str, str]:
    INF = float("inf")
    pair_l: dict = {u: None for u in left}
    pair_r: dict = {}
    dist: dict = {}

    def bfs() -> bool:
        q = deque()
        for u in left:
            if pair_l[u] is None:
                dist[u] = 0
                q.append(u)
            else:
                dist[u] = INF
        found = False
        while q:
            u = q.popleft()
            for v in adj.get(u, []):
                w = pair_r.get(v)
                if w is None:
                    found = True
                elif dist[w] == INF:
                    dist[w] = dist[u] + 1
                    q.append(w)
        return found

    def dfs(u: str) -> bool:
        for v in adj.get(u, []):
            w = pair_r.get(v)
            if w is None or (dist[w] == dist[u] + 1 and dfs(w)):
                pair_l[u], pair_r[v] = v, u
                return True
        dist[u] = INF
        return False

    while bfs():
        for u in left:
            if pair_l[u] is None:
                dfs(u)
    return {u: v for u, v in pair_l.items() if v is not None}


if __name__ == "__main__":
    jobs = {"ann": ["web", "db"], "bo": ["web"], "cy": ["db", "ops"], "di": ["ops"]}
    m = hopcroft_karp(list(jobs), jobs)
    print(m, "size", len(m))
