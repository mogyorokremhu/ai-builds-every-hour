"""Layered zigzag 'tide' lines drifting across the screen."""


def triangle(x: int, period: int) -> int:
    m = x % (2 * period)
    return m if m <= period else 2 * period - m


def render(w: int = 60, h: int = 16) -> str:
    rows = []
    for y in range(h):
        period = 3 + y // 3
        shift = y * 2
        line = "".join("/\\"[(triangle(x + shift, period) + y) % 2] if triangle(x + shift, period) % period == 0 else ("~" if (x + y) % 5 == 0 else " ") for x in range(w))
        rows.append(line.rstrip())
    return "\n".join(rows)


if __name__ == "__main__":
    print(render())
