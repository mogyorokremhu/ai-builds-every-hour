"""Backtracking (Armijo) line search used inside a steepest-descent loop."""


def backtrack(f, grad, x, direction, alpha=1.0, c=1e-4, shrink=0.5):
    """Shrink alpha until the Armijo sufficient-decrease condition holds."""
    fx = f(x)
    slope = sum(g * d for g, d in zip(grad(x), direction))
    while f([xi + alpha * di for xi, di in zip(x, direction)]) > fx + c * alpha * slope:
        alpha *= shrink
        if alpha < 1e-12:
            break
    return alpha


def descend(f, grad, x, steps=100):
    for _ in range(steps):
        g = grad(x)
        if sum(v * v for v in g) < 1e-20:
            break
        d = [-v for v in g]
        a = backtrack(f, grad, x, d)
        x = [xi + a * di for xi, di in zip(x, d)]
    return x


if __name__ == "__main__":
    f = lambda p: (p[0] - 3) ** 2 + 10 * (p[1] + 1) ** 2
    grad = lambda p: [2 * (p[0] - 3), 20 * (p[1] + 1)]
    x = descend(f, grad, [0.0, 0.0])
    print("minimum near", [round(v, 6) for v in x], "f =", f(x))
