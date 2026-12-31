"""Chaos game: jump halfway to a random vertex; a Sierpinski triangle emerges."""
import random

W, H = 64, 32


def main(points: int = 20000, seed: int = 1) -> None:
    rnd = random.Random(seed)
    verts = [(W / 2, 0), (0, H - 1), (W - 1, H - 1)]
    x, y = 10.0, 10.0
    grid = [[" "] * W for _ in range(H)]
    for i in range(points):
        vx, vy = rnd.choice(verts)
        x, y = (x + vx) / 2, (y + vy) / 2
        if i > 20:
            grid[int(y)][int(x)] = "*"
    print("\n".join("".join(r) for r in grid))


if __name__ == "__main__":
    main()
