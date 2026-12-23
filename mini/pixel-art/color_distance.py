"""Compare RGB colours: Euclidean, redmean-weighted and CIE76 Lab distance, plus nearest-palette lookup."""
from __future__ import annotations

import math

RGB = tuple[int, int, int]


def euclid(a: RGB, b: RGB) -> float:
    return math.dist(a, b)


def redmean(a: RGB, b: RGB) -> float:
    """Cheap perceptual approximation ("redmean") of colour distance."""
    r = (a[0] + b[0]) / 2
    dr, dg, db = (a[i] - b[i] for i in range(3))
    return math.sqrt((2 + r / 256) * dr * dr + 4 * dg * dg + (2 + (255 - r) / 256) * db * db)


def to_lab(c: RGB) -> tuple[float, float, float]:
    def lin(v: int) -> float:
        v /= 255
        return v / 12.92 if v <= 0.04045 else ((v + 0.055) / 1.055) ** 2.4
    r, g, b = (lin(v) for v in c)
    x = (0.4124 * r + 0.3576 * g + 0.1805 * b) / 0.95047
    y = 0.2126 * r + 0.7152 * g + 0.0722 * b
    z = (0.0193 * r + 0.1192 * g + 0.9505 * b) / 1.08883
    f = lambda t: t ** (1 / 3) if t > 0.008856 else 7.787 * t + 16 / 116
    fx, fy, fz = f(x), f(y), f(z)
    return 116 * fy - 16, 500 * (fx - fy), 200 * (fy - fz)


def lab76(a: RGB, b: RGB) -> float:
    return math.dist(to_lab(a), to_lab(b))


def nearest(c: RGB, palette: list[RGB], metric=lab76) -> RGB:
    return min(palette, key=lambda p: metric(c, p))


if __name__ == "__main__":
    pal = [(0, 0, 0), (255, 255, 255), (200, 30, 30), (30, 160, 60), (40, 60, 200)]
    for c in [(128, 128, 128), (220, 80, 60), (20, 120, 90)]:
        print(c, "->", {m.__name__: nearest(c, pal, m) for m in (euclid, redmean, lab76)})
