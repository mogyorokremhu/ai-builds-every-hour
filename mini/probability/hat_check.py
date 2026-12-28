"""Hat-check problem: chance nobody gets their own hat back tends to 1/e."""
import math
import random


def exact(n: int) -> float:
    return sum((-1) ** k / math.factorial(k) for k in range(n + 1))


def simulate(n: int, trials: int = 100000, seed: int = 9) -> float:
    rng = random.Random(seed)
    hits = 0
    for _ in range(trials):
        p = list(range(n))
        rng.shuffle(p)
        hits += all(p[i] != i for i in range(n))
    return hits / trials


if __name__ == "__main__":
    for n in (3, 6, 10):
        e, s = exact(n), simulate(n)
        print(f"n={n}: exact={e:.4f} sim={s:.4f}")
        assert abs(e - s) < 0.01
    assert abs(exact(10) - 1 / math.e) < 1e-6
    print("ok")
