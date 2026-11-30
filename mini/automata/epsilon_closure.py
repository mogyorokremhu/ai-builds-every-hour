"""NFA with epsilon moves: closure computation and simulation. Run: python epsilon_closure.py"""
from __future__ import annotations

EPS = ""


def closure(states, trans):
    stack, seen = list(states), set(states)
    while stack:
        s = stack.pop()
        for t in trans.get((s, EPS), ()):
            if t not in seen:
                seen.add(t)
                stack.append(t)
    return seen


def accepts(start, accepting, trans, word: str) -> bool:
    cur = closure({start}, trans)
    for ch in word:
        nxt = set()
        for s in cur:
            nxt |= set(trans.get((s, ch), ()))
        cur = closure(nxt, trans)
        if not cur:
            return False
    return bool(cur & set(accepting))


# (a|b)*abb with epsilon edges
TRANS = {
    (0, EPS): [1, 7], (1, EPS): [2, 4], (2, "a"): [3], (4, "b"): [5],
    (3, EPS): [6], (5, EPS): [6], (6, EPS): [1, 7],
    (7, "a"): [8], (8, "b"): [9], (9, "b"): [10],
}

if __name__ == "__main__":
    print("closure(0) =", sorted(closure({0}, TRANS)))
    for w in ["abb", "aabb", "babb", "ab", "abba", ""]:
        print(f"{w!r:8} -> {accepts(0, [10], TRANS, w)}")
    assert accepts(0, [10], TRANS, "aabb") and not accepts(0, [10], TRANS, "abab")
    print("ok")
