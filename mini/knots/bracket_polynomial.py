"""Kauffman bracket of a link from a PD code, by state-sum.

PD crossing X[a,b,c,d]: A-smoothing joins (a,b),(c,d); B-smoothing joins (a,d),(b,c).
Bracket = sum over states A^(#A-#B) * d^(loops-1), d = -A^2 - A^-2.
Polynomials are dicts {exponent: coeff}.

Usage: python bracket_polynomial.py
"""
from itertools import product


def pmul(p: dict[int, int], q: dict[int, int]) -> dict[int, int]:
    r: dict[int, int] = {}
    for e1, c1 in p.items():
        for e2, c2 in q.items():
            r[e1 + e2] = r.get(e1 + e2, 0) + c1 * c2
    return {e: c for e, c in r.items() if c}


def ppow(p: dict[int, int], n: int) -> dict[int, int]:
    r = {0: 1}
    for _ in range(n):
        r = pmul(r, p)
    return r


def loops(pd: list[tuple[int, ...]], state: tuple[int, ...]) -> int:
    parent: dict[int, int] = {}

    def find(x: int) -> int:
        parent.setdefault(x, x)
        while parent[x] != x:
            parent[x] = parent[parent[x]]
            x = parent[x]
        return x

    for (a, b, c, d), s in zip(pd, state):
        pairs = ((a, b), (c, d)) if s == 0 else ((a, d), (b, c))
        for u, v in pairs:
            parent[find(u)] = find(v)
    return len({find(x) for x in {e for x in pd for e in x}})


def bracket(pd: list[tuple[int, ...]]) -> dict[int, int]:
    delta = {2: -1, -2: -1}
    total: dict[int, int] = {}
    for state in product((0, 1), repeat=len(pd)):
        na = state.count(0)
        term = pmul({na - (len(pd) - na): 1}, ppow(delta, loops(pd, state) - 1))
        for e, c in term.items():
            total[e] = total.get(e, 0) + c
    return {e: c for e, c in sorted(total.items()) if c}


TREFOIL = [(1, 5, 2, 4), (3, 1, 4, 6), (5, 3, 6, 2)]

if __name__ == "__main__":
    print("trefoil bracket:", bracket(TREFOIL))
