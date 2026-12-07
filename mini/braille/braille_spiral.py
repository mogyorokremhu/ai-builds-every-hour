"""Draw an Archimedean spiral using Unicode braille dots (2x4 per character)."""
import math

W, H = 60, 20  # character cells
BITS = [[0x01, 0x08], [0x02, 0x10], [0x04, 0x20], [0x40, 0x80]]


def render() -> str:
    grid = [[0] * W for _ in range(H)]
    pw, ph = W * 2, H * 4
    cx, cy = pw / 2, ph / 2
    t = 0.0
    while t < 6 * math.pi:
        r = t * 2.4
        x, y = int(cx + r * math.cos(t) * 1.0), int(cy + r * math.sin(t))
        if 0 <= x < pw and 0 <= y < ph:
            grid[y // 4][x // 2] |= BITS[y % 4][x % 2]
        t += 0.01
    return "\n".join("".join(chr(0x2800 + c) for c in row) for row in grid)


if __name__ == "__main__":
    print(render())
