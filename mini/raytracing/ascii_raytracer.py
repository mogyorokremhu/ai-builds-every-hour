"""Tiny ASCII ray tracer: three spheres on a floor, one light, hard shadows."""
from __future__ import annotations
import math
from ray_math import add, dot, hit_plane, hit_sphere, mul, norm, sub

RAMP = " .:-=+*#%@"
SPHERES = [((0.0, 0.0, 6.0), 1.5), ((-2.6, -0.5, 7.0), 1.0), ((2.4, -0.7, 5.0), 0.8)]
FLOOR_Y = -1.5
LIGHT = (-4.0, 6.0, 1.0)


def trace(o, d):
    """Return brightness 0..1 for the ray (o, d)."""
    best, kind = None, None
    for i, (c, r) in enumerate(SPHERES):
        t = hit_sphere(o, d, c, r)
        if t is not None and (best is None or t < best):
            best, kind = t, i
    tp = hit_plane(o, d, (0, FLOOR_Y, 0), (0.0, 1.0, 0.0))
    if tp is not None and (best is None or tp < best):
        best, kind = tp, "floor"
    if best is None:
        return 0.0
    p = add(o, mul(d, best))
    n = (0.0, 1.0, 0.0) if kind == "floor" else norm(sub(p, SPHERES[kind][0]))
    to_l = norm(sub(LIGHT, p))
    shade = max(0.0, dot(n, to_l))
    for j, (c, r) in enumerate(SPHERES):  # shadow test
        if j != kind and hit_sphere(p, to_l, c, r) is not None:
            shade *= 0.25
            break
    if kind == "floor":
        check = (math.floor(p[0]) + math.floor(p[2])) % 2
        shade *= 0.5 + 0.3 * check
    return min(1.0, 0.08 + shade)


def render(w: int = 70, h: int = 28) -> str:
    rows = []
    for y in range(h):
        row = ""
        for x in range(w):
            u = (x / w - 0.5) * 2 * 1.0
            v = (0.5 - y / h) * 2 * 0.5 * (h / w) * 2.2
            d = norm((u, v, 1.0))
            b = trace((0.0, 0.5, 0.0), d)
            row += RAMP[min(len(RAMP) - 1, int(b * len(RAMP)))]
        rows.append(row)
    return "\n".join(rows)


if __name__ == "__main__":
    print(render())
