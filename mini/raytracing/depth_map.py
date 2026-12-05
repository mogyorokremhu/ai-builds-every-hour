"""Render an ASCII depth map (nearer = denser) of spheres using the pinhole camera."""
from __future__ import annotations
from camera_rays import Camera
from ray_math import hit_sphere

RAMP = "@%#*+=-:. "
SPHERES = [((0.0, 0.0, 0.0), 1.2), ((1.8, 0.5, -1.5), 0.8), ((-1.7, -0.4, 1.0), 0.6)]


def depth_at(cam, px, py, w, h):
    d = cam.ray(px, py, w, h)
    ts = [t for c, r in SPHERES if (t := hit_sphere(cam.eye, d, c, r)) is not None]
    return min(ts) if ts else None


def render(w=60, h=24, near=2.0, far=9.0):
    cam = Camera((0.0, 1.0, 6.0), (0.0, 0.0, 0.0), fov_deg=50, aspect=w / (h * 2))
    rows = []
    for y in range(h):
        row = ""
        for x in range(w):
            t = depth_at(cam, x, y, w, h)
            if t is None:
                row += " "
            else:
                f = min(1.0, max(0.0, (t - near) / (far - near)))
                row += RAMP[int(f * (len(RAMP) - 2))]
        rows.append(row)
    return "\n".join(rows)


if __name__ == "__main__":
    out = render()
    assert any(ch != " " for ch in out)
    print(out)
