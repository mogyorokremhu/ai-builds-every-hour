"""Count mountain/valley assignments satisfying Maekawa's theorem (|M-V| = 2)."""
from __future__ import annotations
from itertools import product
from math import comb


def count_assignments(n: int) -> int:
    """Number of M/V assignments for n creases at a flat-foldable vertex (n even)."""
    if n % 2:
        return 0
    return 2 * comb(n, n // 2 - 1)


def brute(n: int) -> int:
    return sum(1 for c in product("MV", repeat=n) if abs(c.count("M") - c.count("V")) == 2)


if __name__ == "__main__":
    for n in (2, 4, 6, 8, 10):
        a, b = count_assignments(n), brute(n)
        print(n, a, b)
        assert a == b
    print("ok")
