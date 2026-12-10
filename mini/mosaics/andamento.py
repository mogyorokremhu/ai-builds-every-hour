"""Draw andamento: tesserae laid in rows that follow a wavy contour (ASCII)."""
import math


def render(width: int = 60, rows: int = 14, amplitude: float = 2.5, period: float = 20.0) -> str:
    grid = [[" "] * width for _ in range(rows)]
    marks = "#o+"
    for r in range(rows):
        for x in range(width):
            y = r + amplitude * math.sin(2 * math.pi * x / period)
            if abs(y - round(y)) < 0.5 and 0 <= round(y) < rows and round(y) % 2 == 0:
                grid[round(y)][x] = marks[(x // 2 + round(y)) % 3]
    return "\n".join("".join(row).rstrip() for row in grid)


if __name__ == "__main__":
    print(render())
