"""Render a procedural bitmap (a disc with a ring) as braille art with threshold dithering."""

BAYER = ((0, 8, 2, 10), (12, 4, 14, 6), (3, 11, 1, 9), (15, 7, 13, 5))
BITS = ((0x01, 0x08), (0x02, 0x10), (0x04, 0x20), (0x40, 0x80))


def shade(x: float, y: float) -> float:
    """Brightness 0..1 at normalized coordinates in [-1, 1]."""
    r = (x * x + y * y) ** 0.5
    if r < 0.45:
        return 1.0 - r
    if 0.65 < r < 0.85:
        return 0.55
    return 0.0


def render(cols: int = 40, rows: int = 14) -> str:
    w, h = cols * 2, rows * 4
    lines = []
    for cy in range(rows):
        line = []
        for cx in range(cols):
            code = 0
            for dy in range(4):
                for dx in range(2):
                    px, py = cx * 2 + dx, cy * 4 + dy
                    v = shade(px / (w - 1) * 2 - 1, py / (h - 1) * 2 - 1)
                    if v * 16 > BAYER[py % 4][px % 4]:
                        code |= BITS[dy][dx]
            line.append(chr(0x2800 + code))
        lines.append("".join(line))
    return "\n".join(lines)


if __name__ == "__main__":
    print(render())
