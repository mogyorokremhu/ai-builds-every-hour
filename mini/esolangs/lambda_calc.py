"""Untyped lambda calculus: tiny parser and normal-order reducer with Church numerals."""
import itertools

# terms: ('v', name) | ('l', name, body) | ('a', f, x)


def parse(s: str):
    toks = s.replace("(", " ( ").replace(")", " ) ").replace("\\", " \\ ").replace(".", " . ").split()
    pos = 0

    def term():
        nonlocal pos
        if toks[pos] == "\\":
            name = toks[pos + 1]
            pos += 3
            return ("l", name, term())
        t = atom()
        while pos < len(toks) and toks[pos] != ")":
            t = ("a", t, atom())
        return t

    def atom():
        nonlocal pos
        if toks[pos] == "(":
            pos += 1
            t = term()
            pos += 1
            return t
        pos += 1
        return ("v", toks[pos - 1])

    return term()


def free(t):
    if t[0] == "v": return {t[1]}
    if t[0] == "l": return free(t[2]) - {t[1]}
    return free(t[1]) | free(t[2])


fresh = (f"_{i}" for i in itertools.count())


def subst(t, n, v):
    if t[0] == "v": return v if t[1] == n else t
    if t[0] == "a": return ("a", subst(t[1], n, v), subst(t[2], n, v))
    if t[1] == n: return t
    if t[1] in free(v):
        nn = next(fresh)
        return ("l", nn, subst(subst(t[2], t[1], ("v", nn)), n, v))
    return ("l", t[1], subst(t[2], n, v))


def step(t):
    if t[0] == "a":
        if t[1][0] == "l": return subst(t[1][2], t[1][1], t[2])
        r = step(t[1])
        if r is not None: return ("a", r, t[2])
        r = step(t[2])
        return None if r is None else ("a", t[1], r)
    if t[0] == "l":
        r = step(t[2])
        return None if r is None else ("l", t[1], r)
    return None


def normalize(t, limit=1000):
    for _ in range(limit):
        r = step(t)
        if r is None: return t
        t = r
    raise RuntimeError("no normal form within limit")


def show(t):
    if t[0] == "v": return t[1]
    if t[0] == "l": return f"\\{t[1]}.{show(t[2])}"
    return f"({show(t[1])} {show(t[2])})"


def church(n):
    return "\\f.\\x." + "(f " * n + "x" + ")" * n


def to_int(t):
    c = 0
    body = t[2][2]
    while body[0] == "a":
        c += 1
        body = body[2]
    return c


if __name__ == "__main__":
    plus = "(\\m.\\n.\\f.\\x.m f (n f x))"
    r = normalize(parse(f"{plus} ({church(2)}) ({church(3)})"))
    print(show(r), "=", to_int(r))
