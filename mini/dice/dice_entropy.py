"""Shannon entropy (bits) of the sum of N fair dN-sided dice, vs. the uniform maximum."""
import math
import sys
from collections import Counter
from itertools import product


def sum_entropy(n: int, sides: int) -> float:
    counts = Counter(sum(r) for r in product(range(1, sides + 1), repeat=n))
    total = sides**n
    return -sum(c / total * math.log2(c / total) for c in counts.values())


def main() -> None:
    sides = int(sys.argv[1]) if len(sys.argv) > 1 else 6
    for n in range(1, 6):
        h = sum_entropy(n, sides)
        print(f"{n}d{sides}: H={h:.3f} bits (all outcomes: {n * math.log2(sides):.3f})")


if __name__ == "__main__":
    main()
