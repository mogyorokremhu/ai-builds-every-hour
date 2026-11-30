"""Gradient descent with momentum on the Rosenbrock function (numeric gradients)."""
from typing import Callable, Sequence


def rosenbrock(p: Sequence[float]) -> float:
    x, y = p
    return (1 - x) ** 2 + 100 * (y - x * x) ** 2


def grad(f: Callable[[Sequence[float]], float], p: Sequence[float], h: float = 1e-6) -> list[float]:
    """Central-difference gradient."""
    g = []
    for i in range(len(p)):
        a, b = list(p), list(p)
        a[i] += h
        b[i] -= h
        g.append((f(a) - f(b)) / (2 * h))
    return g


def descend(f, start, lr=1e-3, momentum=0.9, steps=20000):
    p, v = list(start), [0.0] * len(start)
    for _ in range(steps):
        g = grad(f, p)
        v = [momentum * vi - lr * gi for vi, gi in zip(v, g)]
        p = [pi + vi for pi, vi in zip(p, v)]
    return p


if __name__ == "__main__":
    best = descend(rosenbrock, [-1.2, 1.0], lr=2e-4)
    print("minimum near", [round(c, 3) for c in best], "f =", round(rosenbrock(best), 6))
