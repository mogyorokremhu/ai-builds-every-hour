"""Classify states of a Markov chain: communicating classes, recurrent vs transient, period."""
from math import gcd


def reachable(P: list[list[float]], s: int) -> set[int]:
    seen, stack = {s}, [s]
    while stack:
        u = stack.pop()
        for v, p in enumerate(P[u]):
            if p > 0 and v not in seen:
                seen.add(v)
                stack.append(v)
    return seen


def classes(P: list[list[float]]) -> list[tuple[list[int], bool]]:
    """Return (class members, is_recurrent). A class is recurrent iff closed."""
    reach = [reachable(P, i) for i in range(len(P))]
    out, done = [], set()
    for i in range(len(P)):
        if i in done:
            continue
        cls = sorted(j for j in reach[i] if i in reach[j])
        done.update(cls)
        out.append((cls, all(reach[j] <= set(cls) for j in cls)))
    return out


def period(P: list[list[float]], s: int, limit: int = 60) -> int:
    g = 0
    cur = {s}
    for t in range(1, limit + 1):
        cur = {v for u in cur for v, p in enumerate(P[u]) if p > 0}
        if s in cur:
            g = gcd(g, t)
    return g


if __name__ == "__main__":
    P = [[0, 1, 0, 0], [1, 0, 0, 0], [0.5, 0, 0, 0.5], [0, 0, 0, 1]]
    cs = classes(P)
    print(cs)
    assert cs == [([0, 1], True), ([2], False), ([3], True)]
    assert period(P, 0) == 2 and period(P, 3) == 1
    print("ok")
