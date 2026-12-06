"""Domain warping: bend a noise field with another noise field (imports perlin.py).
Usage: python domain_warp.py [seed] [strength]"""
import sys

from perlin import Perlin

SHADES = " .:-=+*#%@"


def warped(pn: Perlin, qn: Perlin, x: float, y: float, strength: float) -> float:
    """Sample pn at (x,y) displaced by two samples of qn."""
    dx = qn.noise(x + 5.2, y + 1.3)
    dy = qn.noise(x + 8.3, y + 2.8)
    return pn.noise(x + strength * dx, y + strength * dy)


def render(seed: int = 3, strength: float = 2.0, w: int = 60, h: int = 24) -> str:
    pn, qn = Perlin(seed), Perlin(seed + 100)
    rows = []
    for j in range(h):
        row = ""
        for i in range(w):
            v = warped(pn, qn, i * 0.09, j * 0.18, strength)
            k = int((min(max(v, -1.0), 0.999) + 1) / 2 * len(SHADES))
            row += SHADES[k]
        rows.append(row)
    return "\n".join(rows)


if __name__ == "__main__":
    s = int(sys.argv[1]) if len(sys.argv) > 1 else 3
    st = float(sys.argv[2]) if len(sys.argv) > 2 else 2.0
    print(render(s, st))
