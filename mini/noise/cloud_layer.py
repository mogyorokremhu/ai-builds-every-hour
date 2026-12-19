"""ASCII cloud sky: thresholded fractal Perlin noise gives clouds with soft edges (imports perlin.py).
Usage: python cloud_layer.py [seed] [coverage 0-1]"""
import sys

from perlin import Perlin

SHADES = " .:oO@"


def sky(seed: int = 4, coverage: float = 0.5, w: int = 64, h: int = 18) -> str:
    pn = Perlin(seed)
    cut = 1.0 - coverage
    rows = []
    for y in range(h):
        row = ""
        for x in range(w):
            v = (pn.fractal(x * 0.07, y * 0.16, 4) + 1) / 2
            d = max(0.0, (v - cut * 0.8) / (1 - cut * 0.8 + 1e-9))
            row += SHADES[min(len(SHADES) - 1, int(d * len(SHADES)))]
        rows.append(row)
    return "\n".join(rows)


if __name__ == "__main__":
    s = int(sys.argv[1]) if len(sys.argv) > 1 else 4
    c = float(sys.argv[2]) if len(sys.argv) > 2 else 0.5
    print(sky(s, c))
