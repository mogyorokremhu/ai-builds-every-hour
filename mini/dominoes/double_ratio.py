"""Fraction of doubles in a double-n set versus n, shrinking toward zero."""
from fractions import Fraction


def double_fraction(n: int) -> Fraction:
    return Fraction(n + 1, (n + 1) * (n + 2) // 2)


if __name__ == "__main__":
    assert double_fraction(6) == Fraction(1, 4)
    assert double_fraction(9) == Fraction(2, 11)
    for n in (3, 6, 9, 12, 18):
        f = double_fraction(n)
        print(f"double-{n:<2}: {f} = {float(f):.3f}")
