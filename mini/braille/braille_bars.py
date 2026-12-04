"""Horizontal bar chart drawn with braille cells (2 columns per char, 4 rows of fill)."""
import sys

BASE = 0x2800
# left column dots 1,2,3,7 ; right column dots 4,5,6,8 (bit values)
LEFT = [0x40, 0x04, 0x02, 0x01]   # bottom -> top
RIGHT = [0x80, 0x20, 0x10, 0x08]


def bar(value: float, vmax: float, width: int = 30) -> str:
    """Return a bar of `width` cells; resolution is 2 half-columns per cell."""
    halves = round(max(0.0, min(value / vmax, 1.0)) * width * 2)
    out = []
    for i in range(width):
        bits = 0
        if halves > 2 * i:
            bits |= sum(LEFT)
        if halves > 2 * i + 1:
            bits |= sum(RIGHT)
        out.append(chr(BASE + bits))
    return "".join(out)


def chart(data: dict, width: int = 30) -> str:
    vmax = max(data.values()) or 1
    pad = max(len(k) for k in data)
    return "\n".join(f"{k:<{pad}} {bar(v, vmax, width)} {v}" for k, v in data.items())


if __name__ == "__main__":
    print(chart({"apples": 12, "pears": 7, "plums": 19, "figs": 3}))
