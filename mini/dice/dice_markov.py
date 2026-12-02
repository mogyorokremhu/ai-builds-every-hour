"""Markov chain on dice: expected number of rolls of a d6 to reach a total of at least N."""
import sys


def expected_rolls(target: int, sides: int = 6) -> float:
    """E[k] = 1 + mean(E[k - r]) for r in 1..sides, with E[k <= 0] = 0."""
    e = [0.0] * (target + 1)
    for k in range(1, target + 1):
        e[k] = 1 + sum(e[max(0, k - r)] for r in range(1, sides + 1)) / sides
    return e[target]


def exact_hit_probability(target: int, sides: int = 6) -> float:
    """Probability that the running total lands exactly on target."""
    p = [0.0] * (target + 1)
    p[0] = 1.0
    for k in range(1, target + 1):
        p[k] = sum(p[k - r] for r in range(1, sides + 1) if k - r >= 0) / sides
    return p[target]


def main() -> None:
    target = int(sys.argv[1]) if len(sys.argv) > 1 else 100
    print(f"expected rolls to reach >= {target}: {expected_rolls(target):.3f}")
    print(f"P(running total hits {target} exactly): {exact_hit_probability(target):.4f} (limit 2/7 = {2/7:.4f})")


if __name__ == "__main__":
    main()
