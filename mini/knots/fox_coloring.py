"""Fox p-colorings of knot diagrams given as arc/crossing tables.

Each crossing is (over, under_a, under_b): arcs are labelled 0..n-1 and the
coloring condition is 2*c[over] == c[under_a] + c[under_b] (mod p).
A knot is p-colorable iff there are non-constant colorings.
"""
from itertools import product

DIAGRAMS = {
    "unknot": (1, [(0, 0, 0)]),
    "trefoil": (3, [(0, 1, 2), (1, 2, 0), (2, 0, 1)]),
    "figure-eight": (4, [(0, 1, 2), (1, 0, 3), (2, 1, 3), (3, 0, 2)]),
}


def count_colorings(arcs: int, crossings: list[tuple[int, int, int]], p: int) -> int:
    total = 0
    for col in product(range(p), repeat=arcs):
        if all((2 * col[o] - col[a] - col[b]) % p == 0 for o, a, b in crossings):
            total += 1
    return total


def is_colorable(arcs: int, crossings, p: int) -> bool:
    """True when a non-trivial (non-constant) p-coloring exists."""
    return count_colorings(arcs, crossings, p) > p


if __name__ == "__main__":
    for name, (arcs, xs) in DIAGRAMS.items():
        row = {p: count_colorings(arcs, xs, p) for p in (3, 5, 7)}
        print(f"{name:13} colorings mod 3,5,7: {row}  3-colorable={is_colorable(arcs, xs, 3)}")
