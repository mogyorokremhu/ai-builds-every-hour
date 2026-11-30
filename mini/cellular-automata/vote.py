"""Vote (B5678/S45678): majority rule; random noise coarsens into stable regions."""
import random
import sys


def step(grid):
    h, w = len(grid), len(grid[0])
    out = [[0] * w for _ in range(h)]
    for y in range(h):
        for x in range(w):
            n = sum(grid[(y + dy) % h][(x + dx) % w] for dy in (-1, 0, 1) for dx in (-1, 0, 1) if dx or dy)
            out[y][x] = 1 if (n >= 4 if grid[y][x] else n >= 5) else 0
    return out


if __name__ == "__main__":
    gens = int(sys.argv[1]) if len(sys.argv) > 1 else 10
    random.seed(3)
    g = [[int(random.random() < 0.5) for _ in range(40)] for _ in range(14)]
    for i in range(gens):
        g = step(g)
    print("\n".join("".join("#" if c else "." for c in r) for r in g))
    print("alive:", sum(map(sum, g)))
