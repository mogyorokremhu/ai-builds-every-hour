"""Aldous-Broder maze: an unbiased perfect maze from a random walk."""
import random
import sys


def generate(w: int, h: int, rng: random.Random | None = None) -> list[str]:
    """Walk randomly; carve whenever a cell is visited for the first time."""
    rng = rng or random.Random()
    grid = [["#"] * (2 * w + 1) for _ in range(2 * h + 1)]
    x, y = rng.randrange(w), rng.randrange(h)
    grid[2 * y + 1][2 * x + 1] = " "
    unvisited = w * h - 1
    while unvisited:
        dx, dy = rng.choice(((1, 0), (-1, 0), (0, 1), (0, -1)))
        nx, ny = x + dx, y + dy
        if not (0 <= nx < w and 0 <= ny < h):
            continue
        if grid[2 * ny + 1][2 * nx + 1] == "#":
            grid[2 * ny + 1][2 * nx + 1] = " "
            grid[2 * y + 1 + dy][2 * x + 1 + dx] = " "
            unvisited -= 1
        x, y = nx, ny
    return ["".join(r) for r in grid]


if __name__ == "__main__":
    seed = int(sys.argv[1]) if len(sys.argv) > 1 else None
    print("\n".join(generate(12, 7, random.Random(seed))))
