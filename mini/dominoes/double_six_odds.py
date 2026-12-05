"""Probabilities for drawing tiles from a double-six boneyard."""
from fractions import Fraction
from itertools import combinations


def tiles(n: int = 6) -> list[tuple[int, int]]:
    return [(a, b) for a in range(n + 1) for b in range(a, n + 1)]


def p_draw_double(k: int = 7, n: int = 6) -> Fraction:
    """P(at least one double in a hand of k tiles)."""
    t = tiles(n)
    d = n + 1
    total = len(t)
    miss = Fraction(1)
    for i in range(k):
        miss *= Fraction(total - d - i, total - i)
    return 1 - miss


def p_have_pip(pip: int, k: int = 7, n: int = 6) -> Fraction:
    """P(a k-tile hand contains at least one tile showing `pip`)."""
    t = tiles(n)
    without = sum(1 for a, b in t if pip not in (a, b))
    miss = Fraction(1)
    for i in range(k):
        miss *= Fraction(without - i, len(t) - i)
    return 1 - miss


if __name__ == "__main__":
    print(f"P(double in 7) = {float(p_draw_double()):.4f}")
    print(f"P(has a 6 in 7) = {float(p_have_pip(6)):.4f}")
    assert p_draw_double(28) == 1
    assert 0 < p_have_pip(3) < 1
    pairs = sum(1 for _ in combinations(tiles(), 2))
    assert pairs == 378
