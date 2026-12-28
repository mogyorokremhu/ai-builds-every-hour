"""Two dice, at least one is a six: P(both six) exact (1/11) vs. simulation."""
import random


def exact() -> float:
    return 1 / 11


def simulate(trials: int = 600000, seed: int = 5) -> float:
    rng = random.Random(seed)
    cond = both = 0
    for _ in range(trials):
        a, b = rng.randint(1, 6), rng.randint(1, 6)
        if a == 6 or b == 6:
            cond += 1
            both += a == 6 and b == 6
    return both / cond


if __name__ == "__main__":
    e, s = exact(), simulate()
    print(f"exact={e:.4f} simulated={s:.4f}")
    assert abs(e - s) < 0.005
    print("ok")
