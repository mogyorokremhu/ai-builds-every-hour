"""NFA union via a fresh start state with epsilon edges. Run: python nfa_union.py"""
from __future__ import annotations

EPS = ""


class NFA:
    def __init__(self, start, accept, delta):
        self.start, self.accept, self.delta = start, set(accept), delta  # delta[(s, ch)] = set

    def closure(self, states):
        stack, seen = list(states), set(states)
        while stack:
            for t in self.delta.get((stack.pop(), EPS), ()):
                if t not in seen:
                    seen.add(t)
                    stack.append(t)
        return seen

    def accepts(self, word: str) -> bool:
        cur = self.closure({self.start})
        for ch in word:
            nxt = set()
            for s in cur:
                nxt |= self.delta.get((s, ch), set())
            cur = self.closure(nxt)
        return bool(cur & self.accept)


def tag(nfa: NFA, k: int) -> NFA:
    f = lambda s: (k, s)
    d = {(f(s), c): {f(t) for t in ts} for (s, c), ts in nfa.delta.items()}
    return NFA(f(nfa.start), {f(a) for a in nfa.accept}, d)


def union(a: NFA, b: NFA) -> NFA:
    a, b = tag(a, 1), tag(b, 2)
    delta = {**a.delta, **b.delta, ("S", EPS): {a.start, b.start}}
    return NFA("S", a.accept | b.accept, delta)


if __name__ == "__main__":
    ends_a = NFA(0, {1}, {(0, "a"): {0, 1}, (0, "b"): {0}})
    starts_b = NFA(0, {1}, {(0, "b"): {1}, (1, "a"): {1}, (1, "b"): {1}})
    u = union(ends_a, starts_b)
    for w in ["", "a", "ba", "ab", "bb", "aab"]:
        assert u.accepts(w) == (ends_a.accepts(w) or starts_b.accepts(w))
        print(repr(w), u.accepts(w))
