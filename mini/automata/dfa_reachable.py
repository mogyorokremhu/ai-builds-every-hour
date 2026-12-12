"""Find reachable and dead (non-co-reachable) states of a DFA. Run: python dfa_reachable.py"""
from __future__ import annotations


def reachable(start, delta):
    seen, stack = {start}, [start]
    while stack:
        s = stack.pop()
        for (p, _), t in delta.items():
            if p == s and t not in seen:
                seen.add(t)
                stack.append(t)
    return seen


def coreachable(accept, delta):
    seen, changed = set(accept), True
    while changed:
        changed = False
        for (p, _), t in delta.items():
            if t in seen and p not in seen:
                seen.add(p)
                changed = True
    return seen


if __name__ == "__main__":
    delta = {(0, "a"): 1, (0, "b"): 2, (1, "a"): 1, (1, "b"): 0,
             (2, "a"): 2, (2, "b"): 2, (3, "a"): 0, (3, "b"): 3}
    r, c = reachable(0, delta), coreachable({1}, delta)
    print("reachable:", sorted(r))
    print("dead:", sorted(r - c))
    print("unreachable:", sorted({s for k in delta for s in (k[0],)} - r))
