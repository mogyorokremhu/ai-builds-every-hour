"""Find prime implicant groups on a 4-variable Karnaugh map (Gray-ordered grid)."""
from itertools import product

GRAY = [0, 1, 3, 2]  # row/column order for two variables


def cell(r: int, c: int) -> int:
    """Minterm number (ABCD) at grid row r, column c."""
    return (GRAY[r] << 2) | GRAY[c]


def rects() -> list[tuple[int, int, int, int]]:
    """All wrap-around rectangles with power-of-two sides: (r, c, h, w)."""
    return [(r, c, h, w) for h, w in product((1, 2, 4), repeat=2)
            for r, c in product(range(4), repeat=2)]


def cells_of(rect: tuple[int, int, int, int]) -> frozenset[int]:
    r, c, h, w = rect
    return frozenset(cell((r + i) % 4, (c + j) % 4) for i in range(h) for j in range(w))


def prime_groups(minterms: set[int]) -> list[frozenset[int]]:
    """Maximal all-ones groups (prime implicants) for the given minterms."""
    good = {cells_of(r) for r in rects() if cells_of(r) <= minterms}
    return sorted((g for g in good if not any(g < h for h in good)), key=lambda g: sorted(g))


if __name__ == "__main__":
    ones = {0, 1, 2, 3, 8, 9, 10, 11}  # = B inverted
    for g in prime_groups(ones):
        print(sorted(g))
    assert prime_groups(ones) == [frozenset(ones)]
    assert prime_groups({5}) == [frozenset({5})]
    assert len(prime_groups(set(range(16)))) == 1
    print("ok")
