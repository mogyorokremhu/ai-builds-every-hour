"""Boneyard draw odds: chance of drawing at least one tile with a given pip from the boneyard."""
from fractions import Fraction
from math import comb


def tiles_with_pip(pip: int, n: int = 6) -> int:
    """Number of tiles in a double-n set showing `pip` on at least one end (n + 1)."""
    assert 0 <= pip <= n
    return n + 1


def prob_at_least_one(boneyard: int, draws: int, good: int) -> Fraction:
    """P(at least one of `good` tiles among `draws` drawn from `boneyard`)."""
    if draws > boneyard:
        raise ValueError("cannot draw more tiles than the boneyard holds")
    return 1 - Fraction(comb(boneyard - good, draws), comb(boneyard, draws))


if __name__ == "__main__":
    # Double-six: 28 tiles, 2 hands of 7 dealt leaves 14 in the boneyard.
    good = tiles_with_pip(3)
    for d in (1, 2, 3, 5):
        p = prob_at_least_one(14, d, good)
        print(f"draw {d}: P(a tile with a 3) = {p} ~ {float(p):.4f}")
    assert good == 7
    assert prob_at_least_one(14, 1, 7) == Fraction(1, 2)
    assert prob_at_least_one(14, 14, 7) == 1
    print("ok")
