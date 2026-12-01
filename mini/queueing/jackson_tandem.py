"""Two M/M/1 queues in tandem (Jackson network): sojourn = 1/(mu1-lam) + 1/(mu2-lam)."""
import random


def simulate(lam: float, mu1: float, mu2: float, n: int = 80000, seed: int = 2) -> float:
    rng = random.Random(seed)
    t = f1 = f2 = total = 0.0
    for _ in range(n):
        t += rng.expovariate(lam)
        s1 = max(t, f1)
        f1 = s1 + rng.expovariate(mu1)
        s2 = max(f1, f2)
        f2 = s2 + rng.expovariate(mu2)
        total += f2 - t
    return total / n


if __name__ == "__main__":
    lam, mu1, mu2 = 0.6, 1.0, 1.2
    theory = 1 / (mu1 - lam) + 1 / (mu2 - lam)
    sim = simulate(lam, mu1, mu2)
    print(f"theory={theory:.3f} simulated={sim:.3f}")
    assert abs(sim - theory) / theory < 0.1
    print("ok")
