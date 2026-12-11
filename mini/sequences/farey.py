"""Farey sequences F_n: reduced fractions in [0,1] with denominator <= n, in order.

Neighbours a/b < c/d satisfy bc - ad = 1; |F_n| = 1 + sum(phi(k)).
Run: python farey.py
"""
from math import gcd


def farey(n: int) -> list[tuple[int, int]]:
    """Generate F_n with the next-term recurrence."""
    a, b, c, d = 0, 1, 1, n
    out = [(a, b)]
    while c <= n:
        k = (n + b) // d
        a, b, c, d = c, d, k * c - a, k * d - b
        out.append((a, b))
    return out


def phi(k: int) -> int:
    return sum(1 for i in range(1, k + 1) if gcd(i, k) == 1)


if __name__ == "__main__":
    f = farey(5)
    print(" ".join(f"{a}/{b}" for a, b in f))
    assert f == [(0, 1), (1, 5), (1, 4), (1, 3), (2, 5), (1, 2), (3, 5), (2, 3), (3, 4), (4, 5), (1, 1)]
    for n in range(1, 12):
        fs = farey(n)
        assert len(fs) == 1 + sum(phi(k) for k in range(1, n + 1))
        assert all(c * b - a * d == 1 for (a, b), (c, d) in zip(fs, fs[1:]))
    print("ok")
