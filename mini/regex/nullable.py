"""Does a regex match the empty string? Computed structurally on a tiny AST and checked against re."""
import re

# AST: ("eps",) ("chr", c) ("alt", a, b) ("cat", a, b) ("star", a) ("plus", a) ("opt", a)


def nullable(n: tuple) -> bool:
    k = n[0]
    if k in ("eps", "star", "opt"):
        return True
    if k == "chr":
        return False
    if k == "alt":
        return nullable(n[1]) or nullable(n[2])
    if k == "cat":
        return nullable(n[1]) and nullable(n[2])
    if k == "plus":
        return nullable(n[1])
    raise ValueError(k)


def to_re(n: tuple) -> str:
    k = n[0]
    if k == "eps":
        return "(?:)"
    if k == "chr":
        return re.escape(n[1])
    if k == "alt":
        return f"(?:{to_re(n[1])}|{to_re(n[2])})"
    if k == "cat":
        return to_re(n[1]) + to_re(n[2])
    return f"(?:{to_re(n[1])}){ {'star': '*', 'plus': '+', 'opt': '?'}[k] }"


if __name__ == "__main__":
    import random
    rng = random.Random(7)

    def gen(d: int) -> tuple:
        if d == 0 or rng.random() < 0.25:
            return rng.choice([("chr", "a"), ("chr", "b"), ("eps",)])
        k = rng.choice(["alt", "cat", "star", "plus", "opt"])
        return (k, gen(d - 1), gen(d - 1)) if k in ("alt", "cat") else (k, gen(d - 1))

    for _ in range(500):
        t = gen(4)
        assert nullable(t) == bool(re.fullmatch(to_re(t), "")), t
    print("500 random regexes: nullable() agrees with re.fullmatch(..., '')")
