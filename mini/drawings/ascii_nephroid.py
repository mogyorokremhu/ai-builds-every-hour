"""Nephroid: the two-cusped 'kidney' curve traced by a circle rolling around a circle twice its size.
python ascii_nephroid.py"""
import math


def main(w: int = 64, h: int = 30) -> None:
    grid = [[" "] * w for _ in range(h)]
    a = 3.4
    for i in range(2000):
        t = i / 2000 * 2 * math.pi
        x = a * (3 * math.cos(t) - math.cos(3 * t))
        y = a * (3 * math.sin(t) - math.sin(3 * t))
        cx = int(w / 2 + x * 1.0)
        cy = int(h / 2 - y * 0.5)
        if 0 <= cx < w and 0 <= cy < h:
            grid[cy][cx] = "*"
    print("\n".join("".join(row).rstrip() for row in grid))


if __name__ == "__main__":
    main()
