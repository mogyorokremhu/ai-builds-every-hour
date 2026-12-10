"""Impatient customers: M/M/1 where customers abandon after an exponential patience time."""
import random


def simulate(lam: float, mu: float, theta: float, n: int = 100_000, seed: int = 3):
    """Return (fraction who abandon, mean wait of those served)."""
    rng = random.Random(seed)
    t = free_at = 0.0
    abandoned = served = 0
    waits = 0.0
    for _ in range(n):
        t += rng.expovariate(lam)
        wait = max(0.0, free_at - t)  # FIFO virtual wait
        if wait > rng.expovariate(theta):
            abandoned += 1
            continue
        served += 1
        waits += wait
        free_at = t + wait + rng.expovariate(mu)
    return abandoned / n, waits / max(served, 1)


if __name__ == "__main__":
    prev = 1.0
    for theta in (2.0, 1.0, 0.5, 0.1):
        ab, w = simulate(1.2, 1.0, theta)  # overloaded: rho = 1.2
        print(f"patience rate {theta:4}: abandon {ab:6.1%}  mean wait served {w:5.2f}")
        assert ab <= prev + 0.01  # more patience -> fewer abandon
        prev = ab
    print("ok: even overloaded queues stay stable when customers leave")
