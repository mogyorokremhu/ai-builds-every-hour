"""Catalan numbers three ways: recurrence, binomial formula, and Dyck-path counting."""
from math import comb


def by_recurrence(n: int) -> list[int]:
    """C(0..n) via C(k+1) = sum C(i)*C(k-i)."""
    c = [1]
    for k in range(n):
        c.append(sum(c[i] * c[k - i] for i in range(k + 1)))
    return c


def by_binomial(n: int) -> int:
    """C(n) = binom(2n, n) / (n + 1)."""
    return comb(2 * n, n) // (n + 1)


def dyck_paths(n: int) -> int:
    """Count balanced parenthesis strings of length 2n by brute force."""
    def go(open_left: int, depth: int) -> int:
        if open_left == 0 and depth == 0:
            return 1
        total = 0
        if open_left:
            total += go(open_left - 1, depth + 1)
        if depth:
            total += go(open_left, depth - 1)
        return total
    return go(n, 0)


if __name__ == "__main__":
    seq = by_recurrence(10)
    assert seq == [1, 1, 2, 5, 14, 42, 132, 429, 1430, 4862, 16796]
    assert all(by_binomial(i) == seq[i] for i in range(11))
    assert all(dyck_paths(i) == seq[i] for i in range(9))
    print(seq)
