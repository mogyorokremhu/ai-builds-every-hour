"""Draw the classic parametric heart curve as ASCII art."""
import math


def heart_points(n: int = 400):
    for i in range(n):
        t = 2 * math.pi * i / n
        x = 16 * math.sin(t) ** 3
        y = 13 * math.cos(t) - 5 * math.cos(2 * t) - 2 * math.cos(3 * t) - math.cos(4 * t)
        yield x, y


def render(w: int = 45, h: int = 22) -> str:
    grid = [[" "] * w for _ in range(h)]
    for x, y in heart_points():
        cx = int(round(w / 2 + x * (w / 40)))
        cy = int(round(h / 2 - y * (h / 34)))
        if 0 <= cx < w and 0 <= cy < h:
            grid[cy][cx] = "*"
    return "\n".join("".join(r).rstrip() for r in grid)


if __name__ == "__main__":
    print(render())
