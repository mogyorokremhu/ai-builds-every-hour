"""Characteristic polynomial via the exact Faddeev-LeVerrier algorithm."""
from fractions import Fraction


def _mul(a, b):
    n = len(a)
    return [[sum(a[i][k] * b[k][j] for k in range(n)) for j in range(n)] for i in range(n)]


def char_poly(m: list[list]) -> list[Fraction]:
    """Coefficients [1, c1, ..., cn] of det(xI - A), highest degree first."""
    n = len(m)
    a = [[Fraction(x) for x in row] for row in m]
    coeffs = [Fraction(1)]
    mk = [[Fraction(int(i == j)) for j in range(n)] for i in range(n)]
    for k in range(1, n + 1):
        am = _mul(a, mk)
        c = -sum(am[i][i] for i in range(n)) / k
        coeffs.append(c)
        mk = [[am[i][j] + (c if i == j else 0) for j in range(n)] for i in range(n)]
    return coeffs


def evaluate(coeffs: list[Fraction], x) -> Fraction:
    """Horner evaluation."""
    r = Fraction(0)
    for c in coeffs:
        r = r * x + c
    return r


if __name__ == "__main__":
    p = char_poly([[2, 1], [1, 3]])
    print([str(c) for c in p])  # x^2 - 5x + 5
    print(evaluate(char_poly([[2, 0], [0, 3]]), 2))  # 0: 2 is an eigenvalue
