"""Eigenvalues and eigenvectors of a 2x2 matrix from the characteristic polynomial."""
import math


def eigen2(a, b, c, d):
    """Return [(eigenvalue, eigenvector)] for [[a, b], [c, d]] (real eigenvalues)."""
    tr, det = a + d, a * d - b * c
    disc = tr * tr - 4 * det
    if disc < 0:
        raise ValueError("complex eigenvalues")
    s = math.sqrt(disc)
    res = []
    for lam in sorted({(tr - s) / 2, (tr + s) / 2}):
        if b != 0:
            v = (b, lam - a)
        elif c != 0:
            v = (lam - d, c)
        else:
            v = (1, 0) if abs(lam - a) < 1e-12 else (0, 1)
        res.append((lam, v))
    return res


if __name__ == "__main__":
    a, b, c, d = 4, 1, 2, 3
    for lam, (x, y) in eigen2(a, b, c, d):
        ax, ay = a * x + b * y, c * x + d * y
        assert abs(ax - lam * x) < 1e-9 and abs(ay - lam * y) < 1e-9
        print(f"lambda={lam:g} v=({x:g}, {y:g})")
    print("ok")
