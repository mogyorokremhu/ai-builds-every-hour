"""M^X/M/1: batch arrivals wait longer than single arrivals at the same load."""
import random


def simulate(batch_mean: float, rho: float = 0.7, n: int = 150_000, seed: int = 5) -> float:
    rng = random.Random(seed)
    mu = 1.0
    lam_batch = rho * mu / batch_mean
    t = free_at = total = 0.0
    count = 0
    for _ in range(n):
        t += rng.expovariate(lam_batch)
        size = 1 + int(rng.expovariate(1 / (batch_mean - 1))) if batch_mean > 1 else 1
        start = max(t, free_at)
        for _ in range(size):
            total += start - t
            count += 1
            start += rng.expovariate(mu)
        free_at = start
    return total / count


if __name__ == "__main__":
    waits = []
    for b in (1, 2, 4):
        w = simulate(b)
        waits.append(w)
        print(f"mean batch size {b}: mean wait {w:6.2f}")
    assert waits[0] < waits[1] < waits[2]
    print("ok: burstiness hurts at equal utilisation")
