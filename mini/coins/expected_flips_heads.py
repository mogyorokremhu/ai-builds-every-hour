"""Expected flips to get n heads in a row with a biased coin (exact formula vs simulation)."""
import random


def expected_flips(n: int, p: float = 0.5) -> float:
    """E = (1 - p^n) / ((1 - p) * p^n)."""
    return (1 - p ** n) / ((1 - p) * p ** n)


def simulate(n: int, p: float = 0.5, trials: int = 20000, seed: int = 1) -> float:
    rng = random.Random(seed)
    total = 0
    for _ in range(trials):
        run = flips = 0
        while run < n:
            flips += 1
            run = run + 1 if rng.random() < p else 0
        total += flips
    return total / trials


if __name__ == "__main__":
    assert expected_flips(1) == 2 and expected_flips(2) == 6 and abs(expected_flips(3) - 14) < 1e-9
    for n in (2, 3, 4):
        print(n, expected_flips(n), round(simulate(n), 2))
