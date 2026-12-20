"""Midpoint-circle and ellipse outlines drawn on a braille dot grid."""
import math

BITS = ((0x01, 0x08), (0x02, 0x10), (0x04, 0x20), (0x40, 0x80))


def render(points: set[tuple[int, int]], w: int, h: int) -> str:
    rows = []
    for cy in range(0, h, 4):
        row = ""
        for cx in range(0, w, 2):
            m = 0
            for dy in range(4):
                for dx in range(2):
                    if (cx + dx, cy + dy) in points:
                        m |= BITS[dy][dx]
            row += chr(0x2800 + m)
        rows.append(row)
    return "\n".join(rows)


def circle(cx: int, cy: int, r: int) -> set[tuple[int, int]]:
    pts, x, y, err = set(), r, 0, 1 - r
    while x >= y:
        for sx, sy in ((x, y), (y, x), (-x, y), (-y, x), (x, -y), (y, -x), (-x, -y), (-y, -x)):
            pts.add((cx + sx, cy + sy))
        y += 1
        if err < 0:
            err += 2 * y + 1
        else:
            x -= 1
            err += 2 * (y - x) + 1
    return pts


def ellipse(cx: int, cy: int, rx: int, ry: int, steps: int = 400) -> set[tuple[int, int]]:
    return {(round(cx + rx * math.cos(2 * math.pi * i / steps)), round(cy + ry * math.sin(2 * math.pi * i / steps))) for i in range(steps)}


def main() -> None:
    pts = circle(20, 20, 18) | circle(20, 20, 9) | ellipse(20, 20, 18, 6)
    print(render(pts, 42, 42))


if __name__ == "__main__":
    main()
