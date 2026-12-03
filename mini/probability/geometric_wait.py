"""Waiting for the first success: geometric distribution, exact vs. simulated."""
import random


def mean_wait(p: float) -> float:
    return 1 / p


def prob_within(p: float, k: int) -> float:
    """P(first success on or before trial k)."""
    return 1 - (1 - p) ** k


def simulate(p: float, trials: int = 200000, seed: int = 9):
    rng = random.Random(seed)
    total = within6 = 0
    for _ in range(trials):
        t = 1
        while rng.random() >= p:
            t += 1
        total += t
        within6 += t <= 6
    return total / trials, within6 / trials


if __name__ == "__main__":
    p = 1 / 6
    m, w = simulate(p)
    print(f"mean wait for a six: exact {mean_wait(p):.3f}, simulated {m:.3f}")
    print(f"P(six within 6 rolls): exact {prob_within(p, 6):.4f}, simulated {w:.4f}")
    assert abs(m - 6) < 0.1 and abs(w - prob_within(p, 6)) < 0.01
    print("ok")
