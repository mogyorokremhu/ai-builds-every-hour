"""Mixing time: steps until total-variation distance to stationarity drops below eps."""


def step(dist: list[float], P: list[list[float]]) -> list[float]:
    n = len(P)
    return [sum(dist[i] * P[i][j] for i in range(n)) for j in range(n)]


def stationary(P: list[list[float]], iters: int = 5000) -> list[float]:
    d = [1 / len(P)] * len(P)
    for _ in range(iters):
        d = step(d, P)
    return d


def mixing_time(P: list[list[float]], eps: float = 0.01) -> int:
    """Worst-case start state; TV distance = half the L1 distance."""
    pi = stationary(P)
    worst = 0
    for s in range(len(P)):
        d = [1.0 if i == s else 0.0 for i in range(len(P))]
        t = 0
        while 0.5 * sum(abs(a - b) for a, b in zip(d, pi)) > eps:
            d = step(d, P)
            t += 1
        worst = max(worst, t)
    return worst


if __name__ == "__main__":
    fast = [[0.5, 0.5], [0.5, 0.5]]
    slow = [[0.95, 0.05], [0.05, 0.95]]
    a, b = mixing_time(fast), mixing_time(slow)
    print("fast chain:", a, "steps; sticky chain:", b, "steps")
    assert a <= 1 and b > 20
    print("ok")
