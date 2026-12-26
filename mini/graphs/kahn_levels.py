"""Group a DAG's nodes into parallel 'levels' (layers that can run together)."""

DEPS = {"a": [], "b": [], "c": ["a"], "d": ["a", "b"], "e": ["c", "d"], "f": ["e"], "g": ["b"]}


def levels(deps):
    """Return a list of sorted layers; raises ValueError on a cycle."""
    indeg = {n: len(p) for n, p in deps.items()}
    users = {n: [] for n in deps}
    for n, ps in deps.items():
        for p in ps:
            users[p].append(n)
    layer = sorted(n for n, d in indeg.items() if d == 0)
    out, done = [], 0
    while layer:
        out.append(layer)
        done += len(layer)
        nxt = []
        for n in layer:
            for m in users[n]:
                indeg[m] -= 1
                if indeg[m] == 0:
                    nxt.append(m)
        layer = sorted(nxt)
    if done != len(deps):
        raise ValueError("cycle detected")
    return out


if __name__ == "__main__":
    for i, l in enumerate(levels(DEPS)):
        print(f"level {i}: {', '.join(l)}")
