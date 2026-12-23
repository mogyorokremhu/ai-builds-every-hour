"""ASCII flickering flame animation. Run: python flame_flicker.py [frames]."""
import random
import sys
import time

FRAMES = [
    ["  )  ", " ( ) ", " )(( ", "(_|_)"],
    ["  (  ", " ) ( ", " (() ", "(_|_)"],
    ["  .  ", " (_) ", " )() ", "(_|_)"],
]


def flame_frames(n: int, seed: int = 1) -> list[list[str]]:
    """Return n randomly chosen flame frames (deterministic for a seed)."""
    rng = random.Random(seed)
    return [rng.choice(FRAMES) for _ in range(n)]


if __name__ == "__main__":
    n = int(sys.argv[1]) if len(sys.argv) > 1 else 8
    for frame in flame_frames(n):
        print("\n".join(frame))
        print()
        time.sleep(0.05)
