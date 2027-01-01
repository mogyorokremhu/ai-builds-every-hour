"""Cycle structure of a row viewed as a permutation: cycle lengths and how many repeats return to rounds."""
from math import lcm


def cycles(row: tuple[int, ...]) -> list[list[int]]:
    """Disjoint cycles of the permutation that takes rounds to `row` (bells numbered from 1)."""
    seen: set[int] = set()
    out: list[list[int]] = []
    for start in range(1, len(row) + 1):
        if start in seen:
            continue
        cyc, b = [], start
        while b not in seen:
            seen.add(b)
            cyc.append(b)
            b = row[b - 1]
        out.append(cyc)
    return out


def order(row: tuple[int, ...]) -> int:
    """How many times the row must be rung as a permutation to return to rounds."""
    return lcm(*(len(c) for c in cycles(row)))


if __name__ == "__main__":
    r = (2, 1, 4, 3, 6, 5)
    assert order(r) == 2 and len(cycles(r)) == 3
    assert order((1, 2, 3, 4)) == 1
    assert order((2, 3, 1, 5, 4)) == 6
    print(cycles((2, 3, 1, 5, 4)), order((2, 3, 1, 5, 4)))
