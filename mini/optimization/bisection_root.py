"""Bisection and secant root finders, with iteration counts."""
import math


def bisect(f, a, b, tol=1e-10):
    fa, fb = f(a), f(b)
    if fa * fb > 0:
        raise ValueError("f(a) and f(b) must have opposite signs")
    n = 0
    while b - a > tol:
        m = (a + b) / 2
        fm = f(m)
        n += 1
        if fa * fm <= 0:
            b, fb = m, fm
        else:
            a, fa = m, fm
    return (a + b) / 2, n


def secant(f, x0, x1, tol=1e-12, limit=60):
    for n in range(1, limit + 1):
        f0, f1 = f(x0), f(x1)
        if f1 == f0:
            break
        x0, x1 = x1, x1 - f1 * (x1 - x0) / (f1 - f0)
        if abs(x1 - x0) < tol:
            return x1, n
    return x1, limit


if __name__ == "__main__":
    f = lambda x: math.cos(x) - x
    print("bisect", bisect(f, 0, 1))
    print("secant", secant(f, 0, 1))
