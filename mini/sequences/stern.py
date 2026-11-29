"""Stern's diatomic sequence and the Calkin-Wilf tree of all positive rationals."""
from fractions import Fraction


def stern(n: int) -> list[int]:
    """s(0..n): s(0)=0, s(1)=1, s(2k)=s(k), s(2k+1)=s(k)+s(k+1)."""
    s = [0, 1]
    for i in range(2, n + 1):
        s.append(s[i // 2] if i % 2 == 0 else s[i // 2] + s[i // 2 + 1])
    return s[: n + 1]


def calkin_wilf(count: int) -> list[Fraction]:
    """Consecutive terms s(k)/s(k+1) enumerate every positive rational once."""
    s = stern(count + 1)
    return [Fraction(s[k], s[k + 1]) for k in range(1, count + 1)]


if __name__ == "__main__":
    assert stern(10) == [0, 1, 1, 2, 1, 3, 2, 3, 1, 4, 3]
    terms = calkin_wilf(200)
    assert len(set(terms)) == 200
    assert terms[:5] == [Fraction(1), Fraction(1, 2), Fraction(2), Fraction(1, 3), Fraction(3, 2)]
    print([str(t) for t in terms[:10]])
