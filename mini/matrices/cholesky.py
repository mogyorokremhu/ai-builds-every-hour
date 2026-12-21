"""Cholesky decomposition A = L L^T for symmetric positive-definite matrices (floats)."""
import math


def cholesky(a: list[list[float]]) -> list[list[float]]:
    """Return lower-triangular L with A = L @ L^T; raise ValueError if A is not SPD."""
    n = len(a)
    if any(len(r) != n for r in a):
        raise ValueError("matrix must be square")
    if any(abs(a[i][j] - a[j][i]) > 1e-9 for i in range(n) for j in range(i)):
        raise ValueError("matrix must be symmetric")
    L = [[0.0] * n for _ in range(n)]
    for i in range(n):
        for j in range(i + 1):
            s = sum(L[i][k] * L[j][k] for k in range(j))
            if i == j:
                d = a[i][i] - s
                if d <= 0:
                    raise ValueError("matrix is not positive definite")
                L[i][j] = math.sqrt(d)
            else:
                L[i][j] = (a[i][j] - s) / L[j][j]
    return L


def solve_spd(a: list[list[float]], b: list[float]) -> list[float]:
    """Solve A x = b via forward then backward substitution."""
    L = cholesky(a)
    n = len(b)
    y = [0.0] * n
    for i in range(n):
        y[i] = (b[i] - sum(L[i][k] * y[k] for k in range(i))) / L[i][i]
    x = [0.0] * n
    for i in reversed(range(n)):
        x[i] = (y[i] - sum(L[k][i] * x[k] for k in range(i + 1, n))) / L[i][i]
    return x


if __name__ == "__main__":
    A = [[4, 12, -16], [12, 37, -43], [-16, -43, 98]]
    print(cholesky(A))  # [[2,0,0],[6,1,0],[-8,5,3]]
    print(solve_spd(A, [1, 2, 3]))
