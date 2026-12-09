"""Generations CA 'Star Wars' (B2/S345/C4): dying cells fade through extra states."""
import random
import sys

BIRTH, SURVIVE, STATES = {2}, {3, 4, 5}, 4


def step(grid):
    h, w = len(grid), len(grid[0])
    new = [[0] * w for _ in range(h)]
    for y in range(h):
        for x in range(w):
            v = grid[y][x]
            if v == 0 or v == 1:
                n = sum(grid[(y + dy) % h][(x + dx) % w] == 1
                        for dy in (-1, 0, 1) for dx in (-1, 0, 1) if dx or dy)
                if v == 0:
                    new[y][x] = 1 if n in BIRTH else 0
                else:
                    new[y][x] = 1 if n in SURVIVE else 2 % STATES
            else:
                new[y][x] = (v + 1) % STATES
    return new


if __name__ == "__main__":
    n = int(sys.argv[1]) if len(sys.argv) > 1 else 5
    rng = random.Random(7)
    g = [[1 if rng.random() < 0.3 else 0 for _ in range(32)] for _ in range(16)]
    for t in range(n):
        print(f"gen {t}  alive={sum(c == 1 for r in g for c in r)}  dying={sum(c > 1 for r in g for c in r)}")
        print("\n".join("".join(" #+."[c] for c in r) for r in g))
        g = step(g)
