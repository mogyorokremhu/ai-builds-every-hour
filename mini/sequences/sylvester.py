"""Sylvester's sequence: a(0)=2, a(n+1)=a(n)^2 - a(n) + 1; reciprocals sum to 1."""
from fractions import Fraction


def sylvester(n: int) -> list[int]:
    a = [2]
    while len(a) < n:
        a.append(a[-1] ** 2 - a[-1] + 1)
    return a[:n]


def egyptian_partial_sum(n: int) -> Fraction:
    """Sum of 1/a(k) for k<n; equals 1 - 1/(a(n)-1)."""
    return sum((Fraction(1, x) for x in sylvester(n)), Fraction(0))


if __name__ == "__main__":
    print(sylvester(6))
    for n in range(1, 6):
        s = egyptian_partial_sum(n)
        assert s == 1 - Fraction(1, sylvester(n + 1)[-1] - 1)
        print(n, s)
