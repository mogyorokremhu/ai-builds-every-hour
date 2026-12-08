"""Levy C curve: replace each segment by two segments at right angles; draws it on an ASCII canvas."""


def levy(order: int) -> list[tuple[float, float]]:
    pts = [(0.0, 0.0), (1.0, 0.0)]
    for _ in range(order):
        out = [pts[0]]
        for (x0, y0), (x1, y1) in zip(pts, pts[1:]):
            dx, dy = x1 - x0, y1 - y0
            out += [((x0 + x1 - dy) / 2 + 0.0, (y0 + y1 + dx) / 2), (x1, y1)]
        pts = out
    return pts


def render(pts, w: int = 60, h: int = 22) -> str:
    xs, ys = [p[0] for p in pts], [p[1] for p in pts]
    x0, x1, y0, y1 = min(xs), max(xs), min(ys), max(ys)
    canvas = [[" "] * w for _ in range(h)]
    for x, y in pts:
        cx = int((x - x0) / (x1 - x0 or 1) * (w - 1))
        cy = int((y1 - y) / (y1 - y0 or 1) * (h - 1))
        canvas[cy][cx] = "#"
    return "\n".join("".join(r) for r in canvas)


if __name__ == "__main__":
    pts = levy(12)
    assert len(pts) == 2 ** 12 + 1
    print(render(pts))
