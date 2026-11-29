"""Cofactor matrix, adjugate and adjugate-based inverse (exact, fractions)."""
from fractions import Fraction


def minor(m, i, j):
    """Matrix with row i and column j removed."""
    return [r[:j] + r[j + 1:] for k, r in enumerate(m) if k != i]


def det(m):
    """Determinant by cofactor expansion along the first row."""
    if len(m) == 1:
        return Fraction(m[0][0])
    return sum((-1) ** j * Fraction(m[0][j]) * det(minor(m, 0, j)) for j in range(len(m)))


def cofactor(m):
    n = len(m)
    if n == 1:
        return [[Fraction(1)]]
    return [[(-1) ** (i + j) * det(minor(m, i, j)) for j in range(n)] for i in range(n)]


def adjugate(m):
    c = cofactor(m)
    return [list(r) for r in zip(*c)]


def inverse(m):
    d = det(m)
    if d == 0:
        raise ValueError("singular matrix")
    return [[x / d for x in row] for row in adjugate(m)]


if __name__ == "__main__":
    a = [[2, 0, 1], [1, 3, 2], [1, 1, 2]]
    inv = inverse(a)
    prod = [[sum(Fraction(a[i][k]) * inv[k][j] for k in range(3)) for j in range(3)] for i in range(3)]
    assert prod == [[1 if i == j else 0 for j in range(3)] for i in range(3)]
    assert adjugate([[1, 2], [3, 4]]) == [[4, -2], [-3, 1]]
    print("adjugate:", adjugate(a))
    print("ok")
