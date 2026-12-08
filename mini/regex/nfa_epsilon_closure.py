"""Epsilon-closure and move sets on a hand-built NFA, with a step-by-step trace."""
NFA = {  # state -> {symbol or '': set(states)}; accepts regex (a|b)*abb
    0: {'': {1, 7}}, 1: {'': {2, 4}}, 2: {'a': {3}}, 3: {'': {6}},
    4: {'b': {5}}, 5: {'': {6}}, 6: {'': {1, 7}}, 7: {'a': {8}}, 8: {'b': {9}}, 9: {'b': {10}}, 10: {},
}
START, ACCEPT = 0, 10


def closure(states: set[int]) -> frozenset[int]:
    """All states reachable from `states` via epsilon edges."""
    seen, stack = set(states), list(states)
    while stack:
        for t in NFA[stack.pop()].get('', ()):
            if t not in seen:
                seen.add(t); stack.append(t)
    return frozenset(seen)


def step(states: frozenset[int], ch: str) -> frozenset[int]:
    return closure({t for s in states for t in NFA[s].get(ch, ())})


def run(text: str, trace: bool = False) -> bool:
    cur = closure({START})
    for ch in text:
        cur = step(cur, ch)
        if trace:
            print(f"  after {ch!r}: {sorted(cur)}")
    return ACCEPT in cur


if __name__ == '__main__':
    import re
    print("closure(0) =", sorted(closure({0})))
    run("abab" "abb", trace=True)
    for w in ["abb", "aabb", "babb", "ab", "abba", "", "bbabb"]:
        assert run(w) == bool(re.fullmatch(r"(a|b)*abb", w)), w
    print("all checks passed")
