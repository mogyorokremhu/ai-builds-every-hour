"""Drossel-Schwabl forest fire model: trees grow, lightning strikes, fires spread. Usage: python forest_fire.py [size] [steps] [seed]"""
import random
import sys


def step(grid, n, rng, p=0.02, f=0.0005):
    new = [row[:] for row in grid]
    for y in range(n):
        for x in range(n):
            c = grid[y][x]
            if c == 2:
                new[y][x] = 0
            elif c == 1:
                burning = any(grid[(y + dy) % n][(x + dx) % n] == 2 for dy, dx in ((1, 0), (-1, 0), (0, 1), (0, -1)))
                if burning or rng.random() < f:
                    new[y][x] = 2
            elif rng.random() < p:
                new[y][x] = 1
    return new


def main() -> None:
    n = int(sys.argv[1]) if len(sys.argv) > 1 else 30
    steps = int(sys.argv[2]) if len(sys.argv) > 2 else 120
    rng = random.Random(int(sys.argv[3]) if len(sys.argv) > 3 else 1)
    grid = [[1 if rng.random() < 0.3 else 0 for _ in range(n)] for _ in range(n)]
    for t in range(steps):
        grid = step(grid, n, rng)
    print("\n".join("".join(" .T"[0] if c == 0 else "T" if c == 1 else "*" for c in row) for row in grid))
    trees = sum(c == 1 for r in grid for c in r)
    print(f"after {steps} steps: tree density {trees / n / n:.2f}")


if __name__ == "__main__":
    main()
