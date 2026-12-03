"""Print a symmetric Fair Isle style colour chart as ASCII."""
import random
import sys


def motif(width: int = 8, height: int = 8, seed: int = 1) -> list[str]:
    rng = random.Random(seed)
    rows = []
    for _ in range(height):
        half = "".join(rng.choice("#.") for _ in range((width + 1) // 2))
        rows.append(half + half[::-1][width % 2:])
    return rows


def repeat(rows: list[str], times: int) -> list[str]:
    return [r * times for r in rows]


if __name__ == "__main__":
    seed = int(sys.argv[1]) if len(sys.argv) > 1 else 1
    for line in repeat(motif(seed=seed), 3):
        print(line)
