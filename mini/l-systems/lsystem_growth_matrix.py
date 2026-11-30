"""Substitution matrix of a D0L system and its dominant eigenvalue (growth rate)."""


def expand(axiom: str, rules: dict, n: int) -> str:
    s = axiom
    for _ in range(n):
        s = "".join(rules.get(c, c) for c in s)
    return s


def matrix(rules: dict, symbols: str) -> list:
    """M[i][j] = how many symbols[i] one symbols[j] produces."""
    return [[rules.get(b, b).count(a) for b in symbols] for a in symbols]


def dominant_eigenvalue(m: list, iters: int = 200) -> float:
    n = len(m)
    v = [1.0] * n
    lam = 0.0
    for _ in range(iters):
        w = [sum(m[i][j] * v[j] for j in range(n)) for i in range(n)]
        lam = max(abs(x) for x in w)
        if lam == 0:
            return 0.0
        v = [x / lam for x in w]
    return lam


if __name__ == "__main__":
    systems = {
        "algae": ("A", {"A": "AB", "B": "A"}),
        "koch": ("F", {"F": "F+F-F-F+F"}),
        "dragon": ("FX", {"X": "X+YF+", "Y": "-FX-Y"}),
    }
    for name, (axiom, rules) in systems.items():
        syms = "".join(sorted(set("".join(rules.values()) + "".join(rules) + axiom)))
        lam = dominant_eigenvalue(matrix(rules, syms))
        a, b = len(expand(axiom, rules, 9)), len(expand(axiom, rules, 10))
        print(f"{name:7s} eigenvalue={lam:.4f}  length ratio gen10/gen9={b / a:.4f}")
