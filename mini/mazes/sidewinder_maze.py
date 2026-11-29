"""Sidewinder maze: row-by-row runs, one random upward link per run (long open top corridor)."""
import random
import sys


def generate(w: int, h: int, rng: random.Random | None = None) -> list[str]:
    """Return an ASCII maze grid; '#' = wall, ' ' = passage."""
    rng = rng or random.Random()
    grid = [["#"] * (2 * w + 1) for _ in range(2 * h + 1)]
    for y in range(h):
        for x in range(w):
            grid[2 * y + 1][2 * x + 1] = " "
    for y in range(h):
        run = []
        for x in range(w):
            run.append(x)
            at_east = x == w - 1
            if y == 0:
                if not at_east:
                    grid[2 * y + 1][2 * x + 2] = " "
                continue
            if at_east or rng.random() < 0.5:
                cx = rng.choice(run)
                grid[2 * y][2 * cx + 1] = " "
                run = []
            else:
                grid[2 * y + 1][2 * x + 2] = " "
    return ["".join(r) for r in grid]


if __name__ == "__main__":
    seed = int(sys.argv[1]) if len(sys.argv) > 1 else None
    print("\n".join(generate(15, 8, random.Random(seed))))
