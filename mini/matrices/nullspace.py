"""Exact null space (kernel) basis of a matrix via fraction RREF."""
from fractions import Fraction


def rref(m):
    a = [[Fraction(x) for x in r] for r in m]
    rows, cols = len(a), len(a[0])
    pivots, r = [], 0
    for c in range(cols):
        p = next((i for i in range(r, rows) if a[i][c] != 0), None)
        if p is None:
            continue
        a[r], a[p] = a[p], a[r]
        a[r] = [x / a[r][c] for x in a[r]]
        for i in range(rows):
            if i != r and a[i][c] != 0:
                f = a[i][c]
                a[i] = [x - f * y for x, y in zip(a[i], a[r])]
        pivots.append(c)
        r += 1
        if r == rows:
            break
    return a, pivots


def nullspace(m):
    """Return a list of basis vectors v with m @ v = 0."""
    a, pivots = rref(m)
    cols = len(m[0])
    basis = []
    for free in (c for c in range(cols) if c not in pivots):
        v = [Fraction(0)] * cols
        v[free] = Fraction(1)
        for row, pc in zip(a, pivots):
            v[pc] = -row[free]
        basis.append(v)
    return basis


if __name__ == "__main__":
    m = [[1, 2, 3], [2, 4, 6], [1, 0, 1]]
    ns = nullspace(m)
    for v in ns:
        assert all(sum(x * y for x, y in zip(r, v)) == 0 for r in m)
        print([str(x) for x in v])
    assert len(ns) == 3 - len(rref(m)[1])
    print("nullity", len(ns), "ok")
