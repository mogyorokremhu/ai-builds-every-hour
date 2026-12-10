"""Frost ferns on a window: diffusion-limited aggregation from the bottom edge, ASCII output.

Usage: python frost_ferns.py [particles] [seed]
"""
import random
import sys

W, H = 60, 24


def grow(particles: int = 250, seed: int = 1):
    rng = random.Random(seed)
    frozen = {(x, H - 1) for x in range(W)}
    top = H - 1
    for _ in range(particles):
        x, y = rng.randrange(W), max(0, top - 6)
        for _ in range(4000):
            dx, dy = rng.choice([(1, 0), (-1, 0), (0, 1), (0, -1), (0, 1)])
            x, y = (x + dx) % W, y + dy
            if y < 0:
                y = 0
            if y >= H:
                break
            if any(((x + a) % W, y + b) in frozen for a, b in ((1, 0), (-1, 0), (0, 1), (0, -1), (1, 1), (-1, 1))):
                frozen.add((x, y))
                top = min(top, y)
                break
    return frozen


if __name__ == "__main__":
    n = int(sys.argv[1]) if len(sys.argv) > 1 else 250
    seed = int(sys.argv[2]) if len(sys.argv) > 2 else 1
    f = grow(n, seed)
    for y in range(H):
        print("".join("#" if (x, y) in f else "." for x in range(W)))
    print(f"{len(f) - W} crystals attached")
