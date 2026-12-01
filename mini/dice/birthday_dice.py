"""Dice birthday problem: probability that n rolls of a d-sided die contain a repeat."""
import random
import sys


def exact_repeat(n: int, sides: int) -> float:
    """P(at least one repeated face in n rolls)."""
    if n > sides:
        return 1.0
    p_unique = 1.0
    for i in range(n):
        p_unique *= (sides - i) / sides
    return 1 - p_unique


def simulate(n: int, sides: int, trials: int = 20000, seed: int = 1) -> float:
    rng = random.Random(seed)
    hits = 0
    for _ in range(trials):
        rolls = [rng.randint(1, sides) for _ in range(n)]
        hits += len(set(rolls)) < n
    return hits / trials


def main() -> None:
    sides = int(sys.argv[1]) if len(sys.argv) > 1 else 365
    for n in (5, 10, 23, 40):
        e, s = exact_repeat(n, sides), simulate(n, sides)
        print(f"n={n:3d} d{sides}: exact={e:.4f} sim={s:.4f}")
        assert abs(e - s) < 0.02
    assert abs(exact_repeat(23, 365) - 0.5073) < 1e-3
    print("ok")


if __name__ == "__main__":
    main()
