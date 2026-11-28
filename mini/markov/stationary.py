"""Stationary distribution of a Markov chain by power iteration."""

STATES = ["Sunny", "Cloudy", "Rainy"]
P = [[0.7, 0.2, 0.1],
     [0.3, 0.4, 0.3],
     [0.2, 0.3, 0.5]]


def step(dist: list[float], p: list[list[float]]) -> list[float]:
    n = len(dist)
    return [sum(dist[i] * p[i][j] for i in range(n)) for j in range(n)]


def stationary(p: list[list[float]], tol: float = 1e-12, max_iter: int = 10000) -> list[float]:
    d = [1 / len(p)] * len(p)
    for _ in range(max_iter):
        nd = step(d, p)
        if max(abs(a - b) for a, b in zip(d, nd)) < tol:
            return nd
        d = nd
    return d


if __name__ == "__main__":
    pi = stationary(P)
    for s, v in zip(STATES, pi):
        print(f"{s:7s} {v:.4f}")
    assert abs(sum(pi) - 1) < 1e-9
    assert all(abs(a - b) < 1e-9 for a, b in zip(pi, step(pi, P)))
    print("ok")
