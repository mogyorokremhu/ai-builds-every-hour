"""Floyd-Steinberg dither of a generated gradient/circle image into braille."""
import math

BITS = [[0x01, 0x08], [0x02, 0x10], [0x04, 0x20], [0x40, 0x80]]


def image(w: int, h: int) -> list[list[float]]:
    """A radial gradient (0..1) with a bright ring."""
    out = []
    for y in range(h):
        row = []
        for x in range(w):
            d = math.hypot(x - w / 2, (y - h / 2) * 1.0) / (min(w, h) / 2)
            row.append(max(0.0, min(1.0, 1 - d + 0.3 * math.sin(d * 8))))
        out.append(row)
    return out


def dither(img: list[list[float]]) -> list[list[int]]:
    """Floyd-Steinberg error diffusion to a 0/1 bitmap."""
    h, w = len(img), len(img[0])
    buf = [r[:] for r in img]
    res = [[0] * w for _ in range(h)]
    for y in range(h):
        for x in range(w):
            old = buf[y][x]
            new = 1 if old >= 0.5 else 0
            res[y][x] = new
            err = old - new
            for dx, dy, f in ((1, 0, 7), (-1, 1, 3), (0, 1, 5), (1, 1, 1)):
                nx, ny = x + dx, y + dy
                if 0 <= nx < w and 0 <= ny < h:
                    buf[ny][nx] += err * f / 16
    return res


def to_braille(bm: list[list[int]]) -> str:
    h, w = len(bm), len(bm[0])
    lines = []
    for cy in range(0, h, 4):
        line = ""
        for cx in range(0, w, 2):
            code = 0
            for dy in range(4):
                for dx in range(2):
                    if cy + dy < h and cx + dx < w and bm[cy + dy][cx + dx]:
                        code |= BITS[dy][dx]
            line += chr(0x2800 + code)
        lines.append(line)
    return "\n".join(lines)


if __name__ == "__main__":
    print(to_braille(dither(image(60, 32))))
