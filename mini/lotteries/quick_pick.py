"""Random quick-pick tickets, optionally seeded."""
import random
import sys


def quick_pick(n: int = 49, k: int = 6, rng: random.Random | None = None) -> list[int]:
    rng = rng or random.Random()
    return sorted(rng.sample(range(1, n + 1), k))


if __name__ == "__main__":
    seed = int(sys.argv[1]) if len(sys.argv) > 1 else None
    rng = random.Random(seed)
    for i in range(5):
        print(f"ticket {i + 1}: {quick_pick(rng=rng)}")
