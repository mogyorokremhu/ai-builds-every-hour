"""Convert a small DFA to a regular expression by state elimination."""


def dfa_to_regex(states, alphabet, delta, start, accepting):
    """delta: {(state, symbol): state}. Returns a regex string ('' = empty word, None = empty language)."""
    S, F = "__s", "__f"
    edges = {}

    def add(a, b, r):
        old = edges.get((a, b))
        edges[(a, b)] = r if old is None else f"({old}|{r})"

    add(S, start, "")
    for q in accepting:
        add(q, F, "")
    for (q, c), t in delta.items():
        add(q, t, c)
    for q in list(states):
        loop = edges.pop((q, q), None)
        mid = f"({loop})*" if loop is not None else ""
        ins = [(a, r) for (a, b), r in edges.items() if b == q]
        outs = [(b, r) for (a, b), r in edges.items() if a == q]
        for (a, _) in ins:
            edges.pop((a, q), None)
        for (b, _) in outs:
            edges.pop((q, b), None)
        for a, r1 in ins:
            for b, r2 in outs:
                add(a, b, r1 + mid + r2)
    return edges.get((S, F))


def _demo():
    import re
    # strings over {a,b} with an even number of a's
    delta = {(0, "a"): 1, (0, "b"): 0, (1, "a"): 0, (1, "b"): 1}
    rx = dfa_to_regex([0, 1], "ab", delta, 0, [0])
    print("regex:", rx)
    from itertools import product
    for n in range(7):
        for w in map("".join, product("ab", repeat=n)):
            assert bool(re.fullmatch(rx, w)) == (w.count("a") % 2 == 0), w
    print("ok")


if __name__ == "__main__":
    _demo()
