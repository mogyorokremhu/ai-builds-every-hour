"""Astroid envelope: a ladder sliding down a wall, drawn as many line segments.
python ascii_astroid.py"""
import math


def main(w: int = 60, h: int = 30, n: int = 40) -> None:
    grid = [[" "] * w for _ in range(h)]
    for k in range(n + 1):
        a = k / n * math.pi / 2
        x1, y1 = (h - 1) * 2 * math.cos(a) * 0.9, 0
        x0, y0 = 0, (h - 1) * math.sin(a) * 0.9
        steps = 120
        for s in range(steps + 1):
            u = s / steps
            x = x1 * (1 - u) + x0 * u
            y = y1 * (1 - u) + y0 * u
            cx, cy = int(x), int(y)
            if 0 <= cx < w and 0 <= cy < h:
                grid[h - 1 - cy][cx] = "."
    print("\n".join("".join(row).rstrip() for row in grid))


if __name__ == "__main__":
    main()
