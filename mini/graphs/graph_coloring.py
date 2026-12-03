"""Greedy (Welsh-Powell) graph colouring."""

EDGES = [("A", "B"), ("A", "C"), ("B", "C"), ("B", "D"), ("C", "D"), ("D", "E"), ("E", "F"), ("F", "D")]


def colour(edges):
    adj = {}
    for a, b in edges:
        adj.setdefault(a, set()).add(b)
        adj.setdefault(b, set()).add(a)
    order = sorted(adj, key=lambda v: (-len(adj[v]), v))
    result = {}
    for v in order:
        used = {result[n] for n in adj[v] if n in result}
        result[v] = next(c for c in range(len(adj)) if c not in used)
    return result


if __name__ == "__main__":
    res = colour(EDGES)
    for v in sorted(res):
        print(v, "-> colour", res[v])
    print("colours used:", len(set(res.values())))
    assert all(res[a] != res[b] for a, b in EDGES)
