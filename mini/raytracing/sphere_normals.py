"""ASCII normal-map of a sphere: the surface normal's z component drives the shading."""
from __future__ import annotations
import math

RAMP = " .:-=+*#%@"


def normal_at(x: float, y: float, r: float = 1.0):
    """Unit surface normal of a sphere seen head-on at screen point (x, y), or None outside."""
    d = r * r - x * x - y * y
    if d < 0:
        return None
    return (x / r, y / r, math.sqrt(d) / r)


def render(w: int = 40, h: int = 20) -> str:
    rows = []
    for j in range(h):
        y = 1 - 2 * (j + 0.5) / h
        row = ""
        for i in range(w):
            x = (2 * (i + 0.5) / w - 1) * (w / h) / 2
            n = normal_at(x, y)
            row += " " if n is None else RAMP[min(9, int(n[2] * 9.99))]
        rows.append(row)
    return "\n".join(rows)


if __name__ == "__main__":
    n = normal_at(0, 0)
    assert n == (0.0, 0.0, 1.0)
    assert normal_at(1.5, 0) is None
    assert abs(sum(c * c for c in normal_at(0.3, 0.4)) - 1) < 1e-12
    print(render())
