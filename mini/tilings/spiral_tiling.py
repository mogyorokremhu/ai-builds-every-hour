"""Tiling the plane with squares of Fibonacci sides (golden spiral rectangle)."""


def fib_squares(n: int) -> list[tuple[int, int, int]]:
    """Return (x, y, side) for n spiral-placed squares; rectangle grows each step."""
    sides = [1, 1]
    while len(sides) < n:
        sides.append(sides[-1] + sides[-2])
    x0, y0, x1, y1 = 0, 0, 1, 1  # bounding box so far (first square)
    out = [(0, 0, 1)]
    for i in range(1, n):
        s = sides[i]
        d = i % 4
        if d == 1:   # attach on the right
            out.append((x1, y0, s)); x1 += s
        elif d == 2:  # attach on top
            out.append((x0, y1, s)); y1 += s
        elif d == 3:  # attach on the left
            out.append((x0 - s, y0, s)); x0 -= s
        else:        # attach on the bottom
            out.append((x0, y0 - s, s)); y0 -= s
    return out


def overlaps(a, b) -> bool:
    ax, ay, asz = a
    bx, by, bsz = b
    return ax < bx + bsz and bx < ax + asz and ay < by + bsz and by < ay + asz


if __name__ == "__main__":
    sq = fib_squares(10)
    for i in range(len(sq)):
        for j in range(i):
            assert not overlaps(sq[i], sq[j]), (i, j)
    area = sum(s * s for _, _, s in sq)
    xs = min(x for x, _, _ in sq), max(x + s for x, _, s in sq)
    ys = min(y for _, y, _ in sq), max(y + s for _, y, s in sq)
    assert area == (xs[1] - xs[0]) * (ys[1] - ys[0])  # perfect rectangle, no gaps
    print("10 squares tile a", xs[1] - xs[0], "x", ys[1] - ys[0], "rectangle")
    print("ok")
