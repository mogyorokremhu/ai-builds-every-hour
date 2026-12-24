"""Newton-Raphson root finding with numeric derivative, compared to bisection step counts."""


def newton(f, x0, tol=1e-12, limit=50, h=1e-7):
    """Return (root, iterations) using a central-difference derivative."""
    x = x0
    for n in range(1, limit + 1):
        d = (f(x + h) - f(x - h)) / (2 * h)
        if d == 0:
            break
        nx = x - f(x) / d
        if abs(nx - x) < tol:
            return nx, n
        x = nx
    return x, limit


if __name__ == "__main__":
    f = lambda x: x ** 3 - 2 * x - 5
    root, n = newton(f, 2.0)
    print(f"root={root:.12f} after {n} iterations, f(root)={f(root):.2e}")
