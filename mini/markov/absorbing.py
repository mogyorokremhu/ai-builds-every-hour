"""Absorbing Markov chain: expected steps to absorption via the fundamental matrix."""
from fractions import Fraction


def expected_steps(Q: list[list[Fraction]]) -> list[Fraction]:
    """Solve (I - Q) t = 1 by Gauss-Jordan elimination; Q = transient-to-transient block."""
    n = len(Q)
    a = [[(1 if i == j else 0) - Q[i][j] for j in range(n)] + [Fraction(1)] for i in range(n)]
    for c in range(n):
        p = next(r for r in range(c, n) if a[r][c] != 0)
        a[c], a[p] = a[p], a[c]
        a[c] = [x / a[c][c] for x in a[c]]
        for r in range(n):
            if r != c and a[r][c] != 0:
                f = a[r][c]
                a[r] = [x - f * y for x, y in zip(a[r], a[c])]
    return [a[i][n] for i in range(n)]


if __name__ == "__main__":
    # Drunkard's walk on 0..4 with absorbing ends: transient states 1,2,3.
    h = Fraction(1, 2)
    Q = [[0, h, 0], [h, 0, h], [0, h, 0]]
    Q = [[Fraction(x) for x in row] for row in Q]
    t = expected_steps(Q)
    print([str(x) for x in t])
    assert t == [3, 4, 3]  # k * (N - k)
    print("ok")
