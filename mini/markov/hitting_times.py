"""Expected hitting times to a target state, solved exactly with Fractions."""
from fractions import Fraction


def hitting_times(P: list[list[Fraction]], target: int) -> list[Fraction]:
    """Solve h[i] = 1 + sum_j P[i][j] h[j] for i != target, h[target] = 0."""
    idx = [i for i in range(len(P)) if i != target]
    n = len(idx)
    a = [[(1 if r == c else 0) - P[idx[r]][idx[c]] for c in range(n)] + [Fraction(1)] for r in range(n)]
    for c in range(n):
        p = next(r for r in range(c, n) if a[r][c] != 0)
        a[c], a[p] = a[p], a[c]
        a[c] = [x / a[c][c] for x in a[c]]
        for r in range(n):
            if r != c and a[r][c] != 0:
                f = a[r][c]
                a[r] = [x - f * y for x, y in zip(a[r], a[c])]
    h = [Fraction(0)] * len(P)
    for r, i in enumerate(idx):
        h[i] = a[r][n]
    return h


if __name__ == "__main__":
    # Random walk on a 5-cycle: expected hitting time of node 0 from k is k*(5-k).
    n = 5
    P = [[Fraction(0)] * n for _ in range(n)]
    for i in range(n):
        P[i][(i + 1) % n] += Fraction(1, 2)
        P[i][(i - 1) % n] += Fraction(1, 2)
    h = hitting_times(P, 0)
    print([str(x) for x in h])
    assert h == [0, 4, 6, 6, 4]
    print("ok")
