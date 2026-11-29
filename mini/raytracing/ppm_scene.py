"""Write a small colored ray-traced scene as a PPM image (stdlib only).

Usage: python ppm_scene.py [out.ppm] [width] [height]
"""
from __future__ import annotations
import sys
from ray_math import add, dot, hit_plane, hit_sphere, mul, norm, sub

SPHERES = [((0.0, 0.0, 5.0), 1.2, (220, 60, 60)),
           ((-2.2, -0.3, 6.0), 0.9, (60, 200, 90)),
           ((2.0, -0.5, 4.5), 0.7, (70, 110, 230))]
LIGHT = (-3.0, 5.0, 0.0)


def shade(o, d, depth=0):
    best, hit = None, None
    for c, r, col in SPHERES:
        t = hit_sphere(o, d, c, r)
        if t is not None and (best is None or t < best):
            best, hit = t, (c, col)
    tp = hit_plane(o, d, (0, -1.0, 0), (0.0, 1.0, 0.0))
    if tp is not None and (best is None or tp < best):
        p = add(o, mul(d, tp))
        col = (230, 230, 230) if (int(p[0] // 1) + int(p[2] // 1)) % 2 else (60, 60, 70)
        hit, best = (None, col), tp
    if best is None:  # sky gradient
        k = 0.5 * (d[1] + 1)
        return (int(255 * (1 - k) + 120 * k), int(255 * (1 - k) + 170 * k), 255)
    p = add(o, mul(d, best))
    c, col = hit
    n = (0.0, 1.0, 0.0) if c is None else norm(sub(p, c))
    to_l = norm(sub(LIGHT, p))
    lam = max(0.0, dot(n, to_l))
    if any(hit_sphere(p, to_l, sc, sr) is not None for sc, sr, _ in SPHERES if sc != c):
        lam *= 0.3
    out = [col[i] * (0.15 + 0.85 * lam) for i in range(3)]
    if c is not None and depth < 1:  # one mirror bounce on spheres
        r = sub(d, mul(n, 2 * dot(d, n)))
        rc = shade(p, norm(r), depth + 1)
        out = [out[i] * 0.75 + rc[i] * 0.25 for i in range(3)]
    return tuple(min(255, int(v)) for v in out)


def render(w: int, h: int) -> bytes:
    data = bytearray()
    for y in range(h):
        for x in range(w):
            u = (x / w - 0.5) * 2
            v = (0.5 - y / h) * 2 * h / w
            data.extend(shade((0.0, 0.5, 0.0), norm((u, v, 1.0))))
    return b"P6\n%d %d\n255\n" % (w, h) + bytes(data)


if __name__ == "__main__":
    out = sys.argv[1] if len(sys.argv) > 1 else "scene.ppm"
    w = int(sys.argv[2]) if len(sys.argv) > 2 else 160
    h = int(sys.argv[3]) if len(sys.argv) > 3 else 90
    with open(out, "wb") as f:
        f.write(render(w, h))
    print(f"wrote {out} ({w}x{h})")
