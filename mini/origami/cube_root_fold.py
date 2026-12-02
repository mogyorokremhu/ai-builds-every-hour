"""Doubling the cube with origami: fold a unit square into thirds to get 2^(1/3).

Uses Messner's classic construction: a point on the bottom edge at x = 2^(1/3) - 1
is found by solving the cubic with a bisection (what the Beloch fold does by hand).
"""


def cbrt2_by_bisection(tol: float = 1e-12) -> float:
    lo, hi = 1.0, 2.0
    while hi - lo > tol:
        mid = (lo + hi) / 2
        if mid ** 3 < 2:
            lo = mid
        else:
            hi = mid
    return (lo + hi) / 2


def thirds_marks(n: int = 3) -> list[float]:
    """Fold-and-halve approximation of 1/3 using binary expansion 0.010101..."""
    x = 0.0
    for k in range(1, n * 4 + 1):
        if k % 2 == 0:
            x += 0.5 ** k
    return [x]


if __name__ == "__main__":
    print("2^(1/3) ~", round(cbrt2_by_bisection(), 10))
    print("1/3 by repeated folds ~", thirds_marks()[0])
