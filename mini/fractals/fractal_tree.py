"""Recursive binary fractal tree drawn on an ASCII canvas."""
import math


def draw(w: int = 79, h: int = 32, depth: int = 6, angle: float = 25.0) -> str:
    grid = [[" "] * w for _ in range(h)]

    def line(x0, y0, x1, y1, ch):
        steps = max(1, int(max(abs(x1 - x0), abs(y1 - y0)) * 2))
        for s in range(steps + 1):
            t = s / steps
            x, y = round(x0 + (x1 - x0) * t), round(y0 + (y1 - y0) * t)
            if 0 <= x < w and 0 <= y < h:
                grid[y][x] = ch

    def branch(x, y, theta, length, d):
        if d == 0:
            return
        x1 = x + math.sin(theta) * length * 1.8  # compensate tall character cells
        y1 = y - math.cos(theta) * length
        line(x, y, x1, y1, "|" if d > 3 else ("/" if theta < 0 else "\\") if d > 1 else "*")
        a = math.radians(angle)
        branch(x1, y1, theta - a, length * 0.72, d - 1)
        branch(x1, y1, theta + a, length * 0.72, d - 1)

    branch(w / 2, h - 1, 0.0, h * 0.28, depth)
    return "\n".join("".join(r).rstrip() for r in grid)


if __name__ == "__main__":
    print(draw())
