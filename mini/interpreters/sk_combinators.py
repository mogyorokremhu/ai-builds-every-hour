"""SKI combinator calculus reducer. Terms: S K I, variables (lowercase), application by juxtaposition.
Usage: python sk_combinators.py "S K K x" """
import sys


def parse(s: str):
    """Parse a term into nested tuples ('app', f, a) or atom strings."""
    toks = s.replace("(", " ( ").replace(")", " ) ").split()
    pos = 0

    def term():
        nonlocal pos
        items = []
        while pos < len(toks) and toks[pos] != ")":
            if toks[pos] == "(":
                pos += 1
                items.append(term())
                pos += 1
            else:
                items.append(toks[pos]); pos += 1
        if not items:
            raise ValueError("empty term")
        t = items[0]
        for a in items[1:]:
            t = ("app", t, a)
        return t
    return term()


def step(t):
    """One leftmost-outermost reduction step; returns (term, changed)."""
    if isinstance(t, str):
        return t, False
    _, f, a = t
    if f == "I":
        return a, True
    if isinstance(f, tuple) and f[1] == "K":
        return f[2], True
    if isinstance(f, tuple) and isinstance(f[1], tuple) and f[1][1] == "S":
        x, y, z = f[1][2], f[2], a
        return ("app", ("app", x, z), ("app", y, z)), True
    nf, ch = step(f)
    if ch:
        return ("app", nf, a), True
    na, ch = step(a)
    return ("app", f, na), ch


def show(t, top=True):
    if isinstance(t, str):
        return t
    s = show(t[1], True) + " " + show(t[2], False)
    return s if top else "(" + s + ")"


def reduce_term(s: str, limit: int = 1000) -> str:
    t = parse(s)
    for _ in range(limit):
        t, ch = step(t)
        if not ch:
            break
    return show(t)


if __name__ == "__main__":
    print(reduce_term(sys.argv[1] if len(sys.argv) > 1 else "S K K x"))
