"""Convert a colour to grey using several methods and compare them.

Usage: python grayscale.py [#rrggbb]
"""
import sys


def average(r: int, g: int, b: int) -> int:
    return round((r + g + b) / 3)


def luma_601(r: int, g: int, b: int) -> int:
    return round(0.299 * r + 0.587 * g + 0.114 * b)


def luma_709(r: int, g: int, b: int) -> int:
    return round(0.2126 * r + 0.7152 * g + 0.0722 * b)


def desaturate(r: int, g: int, b: int) -> int:
    return round((max(r, g, b) + min(r, g, b)) / 2)


METHODS = {"average": average, "luma601": luma_601, "luma709": luma_709, "desaturate": desaturate}

if __name__ == "__main__":
    assert luma_709(255, 255, 255) == 255 and luma_709(0, 0, 0) == 0
    assert average(30, 60, 90) == 60
    h = (sys.argv[1] if len(sys.argv) > 1 else "#ff7f50").lstrip("#")
    rgb = tuple(int(h[i:i + 2], 16) for i in (0, 2, 4))
    for name, fn in METHODS.items():
        g = fn(*rgb)
        print(f"{name:11} {g:3}  #{g:02x}{g:02x}{g:02x}  \x1b[48;2;{g};{g};{g}m      \x1b[0m")
