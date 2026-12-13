"""Ternary search for the minimum of a 1D unimodal function, compared with golden section."""


def ternary(f, a, b, tol=1e-8):
    """Return (x, evaluations). Uses two fresh evaluations per round."""
    evals = 0
    while b - a > tol:
        m1 = a + (b - a) / 3
        m2 = b - (b - a) / 3
        evals += 2
        if f(m1) < f(m2):
            b = m2
        else:
            a = m1
    return (a + b) / 2, evals


if __name__ == "__main__":
    f = lambda x: (x - 2.5) ** 2 + 1
    x, n = ternary(f, -10, 10)
    print(f"min at x={x:.6f} f={f(x):.6f} after {n} evaluations")
