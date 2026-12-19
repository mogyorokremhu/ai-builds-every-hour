"""Side-by-side ASCII strips: white noise vs Perlin noise on the same grid (imports perlin.py).
Usage: python white_vs_perlin.py [seed]"""
import random
import sys

from perlin import Perlin

RAMP = " .:-=+*#%@"


def strip(values: list[list[float]]) -> list[str]:
    return ["".join(RAMP[min(9, max(0, int((v + 1) / 2 * 10)))] for v in row) for row in values]


if __name__ == "__main__":
    seed = int(sys.argv[1]) if len(sys.argv) > 1 else 2
    rng = random.Random(seed)
    pn = Perlin(seed)
    w, h = 30, 12
    white = [[rng.uniform(-1, 1) for _ in range(w)] for _ in range(h)]
    perl = [[pn.noise(x * 0.2, y * 0.2) for x in range(w)] for y in range(h)]
    print("white noise".ljust(w + 4) + "perlin noise")
    for a, b in zip(strip(white), strip(perl)):
        print(a + "    " + b)
