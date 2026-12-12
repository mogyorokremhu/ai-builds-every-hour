"""Hypotrochoid (spirograph) curve drawn as ASCII. Usage: python spirograph_ascii.py [R r d]"""
import math
import sys


def spirograph(R: int = 5, r: int = 3, d: int = 5, width: int = 61, height: int = 31) -> str:
    """Plot x=(R-r)cos t + d cos((R-r)t/r), y=(R-r)sin t - d sin((R-r)t/r)."""
    grid = [[" "] * width for _ in range(height)]
    period = r // math.gcd(R, r)
    scale = min(width / 2 - 1, (height / 2 - 1) * 2) / (R - r + d)
    steps = 4000 * period
    for k in range(steps):
        t = 2 * math.pi * period * k / steps
        x = (R - r) * math.cos(t) + d * math.cos((R - r) * t / r)
        y = (R - r) * math.sin(t) - d * math.sin((R - r) * t / r)
        col = int(round(width / 2 + x * scale))
        row = int(round(height / 2 + y * scale / 2))
        if 0 <= col < width and 0 <= row < height:
            grid[row][col] = "*"
    return "\n".join("".join(line).rstrip() for line in grid)


if __name__ == "__main__":
    args = [int(a) for a in sys.argv[1:4]] or [5, 3, 5]
    print(spirograph(*args))
