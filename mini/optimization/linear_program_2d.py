"""Tiny 2-variable linear program solved by enumerating constraint-intersection vertices."""
from itertools import combinations


def solve(c, constraints):
    """Maximise c.x subject to a.x <= b for (a, b) in constraints (include x,y >= 0 yourself)."""
    best, arg = None, None
    for (a1, b1), (a2, b2) in combinations(constraints, 2):
        det = a1[0] * a2[1] - a1[1] * a2[0]
        if abs(det) < 1e-12:
            continue
        x = (b1 * a2[1] - b2 * a1[1]) / det
        y = (a1[0] * b2 - a2[0] * b1) / det
        if all(a[0] * x + a[1] * y <= b + 1e-9 for a, b in constraints):
            val = c[0] * x + c[1] * y
            if best is None or val > best:
                best, arg = val, (x, y)
    return best, arg


if __name__ == "__main__":
    cons = [((1, 2), 14), ((3, -1), 0), ((1, -1), 2), ((-1, 0), 0), ((0, -1), 0)]
    print(solve((3, 4), cons))
