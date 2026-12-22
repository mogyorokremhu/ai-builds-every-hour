"""Expected value of a die when 1s may be rerolled once (a common RPG house rule)."""
import random


def expected(sides: int = 6) -> float:
    """E = (1/s)*E_base + sum(2..s)/s, where E_base = (s+1)/2."""
    return (1 / sides) * (sides + 1) / 2 + sum(range(2, sides + 1)) / sides


def simulate(sides: int = 6, n: int = 100_000, seed: int = 7) -> float:
    rng = random.Random(seed)
    total = 0
    for _ in range(n):
        r = rng.randint(1, sides)
        if r == 1:
            r = rng.randint(1, sides)
        total += r
    return total / n


if __name__ == "__main__":
    print(f"exact {expected():.4f}  simulated {simulate():.4f}")
