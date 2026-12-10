"""Ecological succession: a grid of patches moving bare -> grass -> shrub -> forest."""
import random

STAGES = " .sT"  # bare, grass, shrub, tree
NAMES = ["bare", "grass", "shrub", "forest"]


def step(grid, rng, p_up=(0.3, 0.15, 0.08), p_fire=0.002):
    """Advance one year: patches may advance a stage (faster near forest) or burn to bare."""
    n = len(grid)
    new = [row[:] for row in grid]
    for y in range(n):
        for x in range(n):
            s = grid[y][x]
            if rng.random() < p_fire * (1 + s):
                new[y][x] = 0
                continue
            if s < 3:
                near = sum(grid[(y + dy) % n][(x + dx) % n] == 3
                           for dy in (-1, 0, 1) for dx in (-1, 0, 1))
                if rng.random() < min(1.0, p_up[s] * (1 + near / 3)):
                    new[y][x] = s + 1
    return new


def census(grid):
    flat = [c for row in grid for c in row]
    return [flat.count(i) / len(flat) for i in range(4)]


if __name__ == "__main__":
    rng = random.Random(4)
    g = [[0] * 24 for _ in range(12)]
    for year in range(0, 121):
        if year % 40 == 0:
            print(f"year {year}: " + ", ".join(f"{n} {f:.0%}" for n, f in zip(NAMES, census(g))))
            print("\n".join("".join(STAGES[c] for c in row) for row in g))
        g = step(g, rng)
