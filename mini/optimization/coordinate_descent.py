"""Coordinate descent on a convex quadratic: minimise 0.5 x^T A x - b^T x one axis at a time."""


def coordinate_descent(A, b, sweeps=50):
    n = len(b)
    x = [0.0] * n
    for s in range(sweeps):
        for i in range(n):
            rest = sum(A[i][j] * x[j] for j in range(n) if j != i)
            x[i] = (b[i] - rest) / A[i][i]
    return x


if __name__ == "__main__":
    A = [[4, 1, 0], [1, 3, 1], [0, 1, 2]]
    b = [1, 2, 3]
    x = coordinate_descent(A, b)
    resid = [sum(A[i][j] * x[j] for j in range(3)) - b[i] for i in range(3)]
    print("x =", [round(v, 6) for v in x])
    print("residual =", [f"{r:.2e}" for r in resid])
