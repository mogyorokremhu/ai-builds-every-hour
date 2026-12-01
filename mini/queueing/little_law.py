"""Little's law (L = lambda * W) verified on a simulated M/M/1 queue."""
import random


def simulate(lam: float, mu: float, n: int = 50000, seed: int = 5):
    """Return (avg customers in system, throughput, avg time in system)."""
    rng = random.Random(seed)
    t = 0.0
    free_at = 0.0
    arrivals, departures = [], []
    for _ in range(n):
        t += rng.expovariate(lam)
        start = max(t, free_at)
        free_at = start + rng.expovariate(mu)
        arrivals.append(t)
        departures.append(free_at)
    horizon = departures[-1]
    area = sum(d - a for a, d in zip(arrivals, departures))
    w = area / n
    return area / horizon, n / horizon, w


if __name__ == "__main__":
    L, lam, W = simulate(0.8, 1.0)
    print(f"L={L:.3f} lambda={lam:.3f} W={W:.3f} lambda*W={lam * W:.3f}")
    assert abs(L - lam * W) < 1e-9, "Little's law violated"
    print("Little's law holds")
