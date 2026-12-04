"""Truchet tiles: random diagonal tiles form flowing maze-like patterns."""
import random


def truchet(w: int = 60, h: int = 24, seed: int = 1) -> str:
    rnd = random.Random(seed)
    return "\n".join("".join(rnd.choice("╱╲") for _ in range(w)) for _ in range(h))


if __name__ == "__main__":
    print(truchet())
