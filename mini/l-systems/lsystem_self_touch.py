"""Count revisited lattice points of a 90-degree turtle path (self-touching curves)."""
from collections import Counter

DIRS = [(1, 0), (0, 1), (-1, 0), (0, -1)]


def expand(axiom: str, rules: dict, n: int) -> str:
    s = axiom
    for _ in range(n):
        s = "".join(rules.get(c, c) for c in s)
    return s


def visits(s: str) -> Counter:
    x = y = h = 0
    seen = Counter({(0, 0): 1})
    for c in s:
        if c in "Ff":
            dx, dy = DIRS[h]
            x, y = x + dx, y + dy
            seen[(x, y)] += 1
        elif c == "+":
            h = (h + 1) % 4
        elif c == "-":
            h = (h - 1) % 4
    return seen


if __name__ == "__main__":
    systems = {
        "hilbert": ("A", {"A": "+BF-AFA-FB+", "B": "-AF+BFB+FA-"}),
        "dragon": ("FX", {"X": "X+YF+", "Y": "-FX-Y"}),
        "koch-quad": ("F", {"F": "F+F-F-F+F"}),
    }
    for name, (axiom, rules) in systems.items():
        for n in (3, 5, 7):
            c = visits(expand(axiom, rules, n))
            rep = sum(1 for v in c.values() if v > 1)
            print(f"{name:10s} gen{n}: points={len(c):6d} revisited={rep:5d} max visits={max(c.values())}")
