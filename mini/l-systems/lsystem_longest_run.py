"""Longest run of identical symbols in each generation of a few L-systems."""
from itertools import groupby

SYSTEMS = {
    "fibonacci": ("A", {"A": "AB", "B": "A"}),
    "thue-morse": ("A", {"A": "AB", "B": "BA"}),
    "cantor": ("A", {"A": "ABA", "B": "BBB"}),
    "plant": ("X", {"X": "F+[[X]-X]-F[-FX]+X", "F": "FF"}),
}


def longest_run(s: str) -> tuple:
    best = max(((len(list(g)), k) for k, g in groupby(s)), default=(0, ""))
    return best


if __name__ == "__main__":
    for name, (axiom, rules) in SYSTEMS.items():
        s, row = axiom, []
        for n in range(8):
            row.append(longest_run(s))
            s = "".join(rules.get(c, c) for c in s)
        print(name.ljust(10), " ".join(f"{k}x{n}" for n, k in row))
