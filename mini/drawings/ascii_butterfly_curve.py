"""Temple Fay's butterfly curve drawn on a character grid.
python ascii_butterfly_curve.py"""
import math


def main(w: int = 70, h: int = 34) -> None:
    grid = [[" "] * w for _ in range(h)]
    for i in range(20000):
        t = i / 20000 * 12 * math.pi
        r = math.exp(math.cos(t)) - 2 * math.cos(4 * t) - math.sin(t / 12) ** 5
        x, y = r * math.sin(t), r * math.cos(t)
        cx, cy = int(w / 2 + x * 7.5), int(h / 2 - y * 3.4 + 2)
        if 0 <= cx < w and 0 <= cy < h:
            grid[cy][cx] = "#"
    print("\n".join("".join(row).rstrip() for row in grid))


if __name__ == "__main__":
    main()
