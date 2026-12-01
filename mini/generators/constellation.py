"""Random ASCII constellation: python constellation.py [stars] [seed]"""
import random
import sys

W, H = 40, 12


def constellation(n: int, rng: random.Random) -> str:
    pts = [(rng.randrange(W), rng.randrange(H)) for _ in range(n)]
    grid = [[" "] * W for _ in range(H)]
    for (x0, y0), (x1, y1) in zip(pts, pts[1:]):
        steps = max(abs(x1 - x0), abs(y1 - y0)) or 1
        for i in range(steps + 1):
            x = x0 + (x1 - x0) * i // steps
            y = y0 + (y1 - y0) * i // steps
            grid[y][x] = "."
    for x, y in pts:
        grid[y][x] = "*"
    return "\n".join("".join(r) for r in grid)


if __name__ == "__main__":
    n = int(sys.argv[1]) if len(sys.argv) > 1 else 6
    rng = random.Random(int(sys.argv[2]) if len(sys.argv) > 2 else None)
    print(constellation(n, rng))
