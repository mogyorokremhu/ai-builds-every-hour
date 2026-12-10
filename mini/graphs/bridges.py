"""Find bridge edges of an undirected graph (low-link DFS)."""


def bridges(n: int, edges: list[tuple[int, int]]) -> list[tuple[int, int]]:
    adj = [[] for _ in range(n)]
    for i, (u, v) in enumerate(edges):
        adj[u].append((v, i))
        adj[v].append((u, i))
    disc = [-1] * n
    low = [0] * n
    out: list[tuple[int, int]] = []
    timer = 0

    def dfs(u: int, pe: int) -> None:
        nonlocal timer
        disc[u] = low[u] = timer
        timer += 1
        for v, i in adj[u]:
            if i == pe:
                continue
            if disc[v] == -1:
                dfs(v, i)
                low[u] = min(low[u], low[v])
                if low[v] > disc[u]:
                    out.append((u, v))
            else:
                low[u] = min(low[u], disc[v])

    for s in range(n):
        if disc[s] == -1:
            dfs(s, -1)
    return sorted(tuple(sorted(e)) for e in out)


if __name__ == "__main__":
    # two triangles joined by a single edge (2, 3)
    E = [(0, 1), (1, 2), (2, 0), (2, 3), (3, 4), (4, 5), (5, 3)]
    print("bridges:", bridges(6, E))
