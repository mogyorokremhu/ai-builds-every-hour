"""Side-view terrain silhouette from 1D fractal Perlin noise, with water level (imports perlin.py).
Usage: python terrain_slice.py [seed] [water 0-1]"""
import sys

from perlin import Perlin


def heights(seed: int, w: int, h: int) -> list[int]:
    pn = Perlin(seed)
    return [int((pn.fractal(x * 0.06, 0.5, 4) + 1) / 2 * (h - 1)) for x in range(w)]


def render(seed: int = 6, water: float = 0.4, w: int = 70, h: int = 16) -> str:
    hs = heights(seed, w, h)
    wl = int(water * (h - 1))
    out = []
    for y in range(h - 1, -1, -1):
        row = ""
        for x in range(w):
            if y < hs[x]:
                row += "#"
            elif y == hs[x]:
                row += "^" if hs[x] > wl else "_"
            else:
                row += "~" if y <= wl else " "
        out.append(row)
    return "\n".join(out)


if __name__ == "__main__":
    s = int(sys.argv[1]) if len(sys.argv) > 1 else 6
    wt = float(sys.argv[2]) if len(sys.argv) > 2 else 0.4
    print(render(s, wt))
