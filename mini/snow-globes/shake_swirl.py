"""Shake a snow globe: a toy 2D swirl that stirs flakes, then lets them drift down.

Text rendering of a grid; deterministic with a seed."""
import random


def shake(n: int, w: int, h: int, seed: int = 1) -> list[list[float]]:
    rng = random.Random(seed)
    return [[rng.uniform(0, w - 1), rng.uniform(0, h - 1)] for _ in range(n)]


def step(flakes: list[list[float]], w: int, h: int, rng: random.Random) -> None:
    for f in flakes:
        f[0] = min(w - 1, max(0, f[0] + rng.uniform(-0.6, 0.6)))
        f[1] = min(h - 1, f[1] + rng.uniform(0.1, 0.5))


def render(flakes: list[list[float]], w: int, h: int) -> str:
    grid = [[" "] * w for _ in range(h)]
    for x, y in flakes:
        grid[int(y)][int(x)] = "*"
    return "\n".join("|" + "".join(r) + "|" for r in grid) + "\n+" + "-" * w + "+"


if __name__ == "__main__":
    W, H = 24, 8
    rng = random.Random(7)
    fl = shake(30, W, H)
    for _ in range(40):
        step(fl, W, H, rng)
    print(render(fl, W, H))
    low = sum(1 for _, y in fl if y >= H - 1)
    assert low > len(fl) // 2
    print("ok")
