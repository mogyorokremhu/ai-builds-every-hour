"""Power iteration for the dominant eigenpair, with Rayleigh-quotient estimate."""
import math


def matvec(a, v):
    return [sum(x * y for x, y in zip(row, v)) for row in a]


def power_iteration(a, iters: int = 500, tol: float = 1e-12):
    """Return (eigenvalue, unit eigenvector, iterations used) for the dominant eigenvalue."""
    n = len(a)
    v = [1.0 / math.sqrt(n)] * n
    lam = 0.0
    for it in range(1, iters + 1):
        w = matvec(a, v)
        norm = math.sqrt(sum(x * x for x in w))
        if norm == 0:
            return 0.0, v, it
        w = [x / norm for x in w]
        new = sum(x * y for x, y in zip(w, matvec(a, w)))  # Rayleigh quotient
        if abs(new - lam) < tol:
            return new, w, it
        lam, v = new, w
    return lam, v, iters


if __name__ == "__main__":
    lam, vec, n = power_iteration([[2, 1], [1, 3]])
    print(round(lam, 6), [round(x, 4) for x in vec], n)  # 3.618034
