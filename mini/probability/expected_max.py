"""Expected maximum of n dice rolls: exact formula vs. simulation."""
import random


def expected_max(n: int, sides: int = 6) -> float:
    """E[max] = sum_k k * (k^n - (k-1)^n) / sides^n."""
    return sum(k * (k**n - (k - 1) ** n) for k in range(1, sides + 1)) / sides**n


def simulate(n: int, sides: int = 6, trials: int = 200000, seed: int = 5) -> float:
    rng = random.Random(seed)
    return sum(max(rng.randint(1, sides) for _ in range(n)) for _ in range(trials)) / trials


if __name__ == "__main__":
    for n in (1, 2, 3, 5):
        e, s = expected_max(n), simulate(n)
        print(f"n={n}: exact {e:.4f}, simulated {s:.4f}")
        assert abs(e - s) < 0.02
    assert abs(expected_max(1) - 3.5) < 1e-12
    print("ok")
