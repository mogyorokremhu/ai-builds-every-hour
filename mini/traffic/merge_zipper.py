"""Zipper merge: two lanes alternate into one; compare throughput with early merging.

Usage: python merge_zipper.py [seed]
"""
import random
import sys


def simulate(zipper: bool, steps: int = 2000, seed: int = 1) -> int:
    """Count cars passing the merge point. Zipper alternates; early merge loses slots to hesitation."""
    rng = random.Random(seed)
    passed, turn = 0, 0
    for _ in range(steps):
        a, b = rng.random() < 0.8, rng.random() < 0.8  # car waiting in each lane
        if zipper:
            if (turn == 0 and a) or (turn == 1 and b) or (a ^ b):
                passed += 1
                turn ^= 1
        else:
            # one lane closed early: only lane A feeds, and 15% of slots lost to gap-seeking
            if a and rng.random() > 0.15:
                passed += 1
    return passed


def main() -> None:
    seed = int(sys.argv[1]) if len(sys.argv) > 1 else 1
    z, e = simulate(True, seed=seed), simulate(False, seed=seed)
    print(f"zipper merge : {z} cars / 2000 steps")
    print(f"early merge  : {e} cars / 2000 steps")
    print(f"gain: {100 * (z - e) / e:.0f}%")


if __name__ == "__main__":
    main()
