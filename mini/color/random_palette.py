"""Seeded random palette with evenly spread hues and similar lightness.

Usage: python random_palette.py [seed] [count]
"""
import colorsys
import random
import sys


def make_palette(seed: int, count: int = 5) -> list[str]:
    rng = random.Random(seed)
    base = rng.random()
    sat = rng.uniform(0.45, 0.85)
    light = rng.uniform(0.45, 0.65)
    out = []
    for i in range(count):
        r, g, b = colorsys.hls_to_rgb((base + i / count) % 1.0, light, sat)
        out.append("#{:02x}{:02x}{:02x}".format(round(r * 255), round(g * 255), round(b * 255)))
    return out


if __name__ == "__main__":
    assert make_palette(1, 4) == make_palette(1, 4) and len(make_palette(2, 7)) == 7
    seed = int(sys.argv[1]) if len(sys.argv) > 1 else 42
    n = int(sys.argv[2]) if len(sys.argv) > 2 else 5
    for hx in make_palette(seed, n):
        r, g, b = (int(hx[i:i + 2], 16) for i in (1, 3, 5))
        print(f"{hx}  \x1b[48;2;{r};{g};{b}m        \x1b[0m")
