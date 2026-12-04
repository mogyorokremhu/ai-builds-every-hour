"""Plot a sine wave sideways down the terminal using braille sub-pixels."""
import math


def render(width: int = 40, height_cells: int = 12, cycles: float = 2.0) -> str:
    cols = width * 2
    rows = height_cells * 4
    grid = [[False] * cols for _ in range(rows)]
    for x in range(cols):
        y = (math.sin(2 * math.pi * cycles * x / cols) + 1) / 2
        grid[min(rows - 1, int(y * (rows - 1)))][x] = True
    # dot positions: (row, col, bit) per braille dot
    pos = [(0, 0, 0x01), (1, 0, 0x02), (2, 0, 0x04), (0, 1, 0x08), (1, 1, 0x10), (2, 1, 0x20), (3, 0, 0x40), (3, 1, 0x80)]
    lines = []
    for cy in range(height_cells):
        line = []
        for cx in range(width):
            bits = 0
            for r, c, b in pos:
                if grid[cy * 4 + r][cx * 2 + c]:
                    bits |= b
            line.append(chr(0x2800 + bits))
        lines.append("".join(line))
    return "\n".join(lines)


if __name__ == "__main__":
    print(render())
