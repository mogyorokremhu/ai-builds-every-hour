"""Check equivalence of two DFAs by BFS over the product (Hopcroft-Karp style). Run: python dfa_equivalence.py"""
from __future__ import annotations
from collections import deque


def equivalent(a, b, alphabet: str):
    """a, b: (start, accepting_set, delta) with total delta. Returns (True, None) or (False, witness)."""
    (sa, fa, da), (sb, fb, db) = a, b
    seen = {(sa, sb)}
    q = deque([((sa, sb), "")])
    while q:
        (p, r), w = q.popleft()
        if (p in fa) != (r in fb):
            return False, w
        for ch in alphabet:
            nxt = (da[(p, ch)], db[(r, ch)])
            if nxt not in seen:
                seen.add(nxt)
                q.append((nxt, w + ch))
    return True, None


def mod(n):
    return (0, {0}, {(s, b): (s * 2 + int(b)) % n for s in range(n) for b in "01"})


def mod_redundant(n, copies=2):
    """Same language as mod(n) but with duplicated states (non-minimal)."""
    d = {}
    for c in range(copies):
        for s in range(n):
            for b in "01":
                d[((s, c), b)] = ((s * 2 + int(b)) % n, (c + 1) % copies)
    return ((0, 0), {(0, c) for c in range(copies)}, d)


if __name__ == "__main__":
    print(equivalent(mod(3), mod_redundant(3), "01"))
    print(equivalent(mod(3), mod(5), "01"))
    ok, w = equivalent(mod(4), mod(2), "01")
    assert not ok and w is not None
    assert equivalent(mod(5), mod_redundant(5, 3), "01")[0]
    print("ok")
