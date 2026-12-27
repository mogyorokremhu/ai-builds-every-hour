"""DFA -> regular expression by state elimination (GNFA method)."""


def dfa_to_regex(states, alphabet, delta, start, accepting):
    """delta: {(state, symbol): state}. Returns a regex string ('' = epsilon, None = empty language)."""
    S, F = "^S", "^F"
    edges = {}

    def add(a, b, r):
        old = edges.get((a, b))
        edges[(a, b)] = r if old is None else f"({old}|{r})"

    for (q, c), t in delta.items():
        add(q, t, c)
    add(S, start, "")
    for f in accepting:
        add(f, F, "")
    for q in list(states):
        loop = edges.pop((q, q), None)
        mid = f"({loop})*" if loop else ""
        ins = [(a, r) for (a, b), r in edges.items() if b == q]
        outs = [(b, r) for (a, b), r in edges.items() if a == q]
        for a, _ in ins:
            edges.pop((a, q), None)
        for b, _ in outs:
            edges.pop((q, b), None)
        for a, r1 in ins:
            for b, r2 in outs:
                add(a, b, f"{r1}{mid}{r2}")
    return edges.get((S, F))


if __name__ == "__main__":
    import re
    # Binary strings with an even number of 1s.
    d = {("e", "0"): "e", ("e", "1"): "o", ("o", "0"): "o", ("o", "1"): "e"}
    rx = dfa_to_regex(["e", "o"], "01", d, "e", ["e"])
    print("regex:", rx)
    for w in ["", "0", "11", "101", "1101", "0110"]:
        print(repr(w), bool(re.fullmatch(rx, w)), w.count("1") % 2 == 0)
