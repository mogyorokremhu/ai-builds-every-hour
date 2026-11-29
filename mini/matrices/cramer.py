"""Solve linear systems with Cramer's rule (exact fractions)."""
from fractions import Fraction


def det(m):
    """Determinant via fraction Gaussian elimination."""
    a = [[Fraction(x) for x in r] for r in m]
    n, d = len(a), Fraction(1)
    for c in range(n):
        p = next((r for r in range(c, n) if a[r][c] != 0), None)
        if p is None:
            return Fraction(0)
        if p != c:
            a[c], a[p] = a[p], a[c]
            d = -d
        d *= a[c][c]
        for r in range(c + 1, n):
            f = a[r][c] / a[c][c]
            for k in range(c, n):
                a[r][k] -= f * a[c][k]
    return d


def cramer(a, b):
    """Solve a x = b; raises ValueError if a is singular."""
    d = det(a)
    if d == 0:
        raise ValueError("singular system")
    out = []
    for j in range(len(a)):
        m = [row[:j] + [b[i]] + row[j + 1:] for i, row in enumerate(a)]
        out.append(det(m) / d)
    return out


if __name__ == "__main__":
    x = cramer([[2, 1, -1], [-3, -1, 2], [-2, 1, 2]], [8, -11, -3])
    assert x == [2, 3, -1], x
    print("solution:", [str(v) for v in x])
    print("ok")
