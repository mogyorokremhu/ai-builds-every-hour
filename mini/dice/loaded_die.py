"""Loaded die: estimate face weights from observed rolls and test fairness (chi-square)."""
import random
import sys


def chi_square(counts: list[int]) -> float:
    """Chi-square statistic against a uniform die."""
    n = sum(counts)
    exp = n / len(counts)
    return sum((c - exp) ** 2 / exp for c in counts)


def estimate_weights(counts: list[int]) -> list[float]:
    n = sum(counts)
    return [c / n for c in counts]


def is_fair(counts: list[int], critical: float = 11.07) -> bool:
    """Default critical value is chi-square(5 dof, p=0.05) for a d6."""
    return chi_square(counts) < critical


def main() -> None:
    rolls = int(sys.argv[1]) if len(sys.argv) > 1 else 600
    random.seed(1)
    for name, weights in (("fair", [1] * 6), ("loaded", [1, 1, 1, 1, 1, 2])):
        counts = [0] * 6
        for f in random.choices(range(6), weights, k=rolls):
            counts[f] += 1
        print(f"{name:7} counts={counts} chi2={chi_square(counts):.2f} fair={is_fair(counts)}")


if __name__ == "__main__":
    main()
