"""Line plots in the terminal using braille cells as a 2x4 sub-pixel canvas."""
import math


class Canvas:
    BITS = ((0x01, 0x08), (0x02, 0x10), (0x04, 0x20), (0x40, 0x80))

    def __init__(self, cols: int, rows: int):
        self.cols, self.rows = cols, rows
        self.cells = [[0] * cols for _ in range(rows)]

    def set(self, x: int, y: int) -> None:
        if 0 <= x < self.cols * 2 and 0 <= y < self.rows * 4:
            self.cells[y // 4][x // 2] |= self.BITS[y % 4][x % 2]

    def line(self, x0: int, y0: int, x1: int, y1: int) -> None:
        dx, dy = abs(x1 - x0), -abs(y1 - y0)
        sx, sy = (1 if x0 < x1 else -1), (1 if y0 < y1 else -1)
        err = dx + dy
        while True:
            self.set(x0, y0)
            if (x0, y0) == (x1, y1):
                break
            e2 = 2 * err
            if e2 >= dy:
                err += dy; x0 += sx
            if e2 <= dx:
                err += dx; y0 += sy

    def render(self) -> str:
        return "\n".join("".join(chr(0x2800 + c) for c in row) for row in self.cells)


def plot(fn, x0: float, x1: float, cols: int = 60, rows: int = 12) -> str:
    cv = Canvas(cols, rows)
    w, h = cols * 2, rows * 4
    ys = [fn(x0 + (x1 - x0) * i / (w - 1)) for i in range(w)]
    lo, hi = min(ys), max(ys)
    span = (hi - lo) or 1.0
    pts = [(i, h - 1 - round((y - lo) / span * (h - 1))) for i, y in enumerate(ys)]
    for a, b in zip(pts, pts[1:]):
        cv.line(*a, *b)
    return cv.render()


if __name__ == "__main__":
    print(plot(math.sin, 0, 4 * math.pi))
    print()
    print(plot(lambda x: math.sin(x) * math.exp(-x / 6), 0, 6 * math.pi))
