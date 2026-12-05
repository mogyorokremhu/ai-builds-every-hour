"""Pinhole camera: generate primary ray directions for a pixel grid with a look-at basis."""
from __future__ import annotations
import math
from ray_math import add, cross, mul, norm, sub


class Camera:
    def __init__(self, eye, target, up=(0.0, 1.0, 0.0), fov_deg=60.0, aspect=1.0):
        self.eye = eye
        self.w = norm(sub(eye, target))
        self.u = norm(cross(up, self.w))
        self.v = cross(self.w, self.u)
        self.half_h = math.tan(math.radians(fov_deg) / 2)
        self.half_w = self.half_h * aspect

    def ray(self, px, py, width, height):
        """Unit direction through pixel (px, py) center; py=0 is the top row."""
        x = (2 * (px + 0.5) / width - 1) * self.half_w
        y = (1 - 2 * (py + 0.5) / height) * self.half_h
        d = add(add(mul(self.u, x), mul(self.v, y)), mul(self.w, -1))
        return norm(d)


if __name__ == "__main__":
    cam = Camera((0, 0, 5), (0, 0, 0), fov_deg=90, aspect=2.0)
    c = cam.ray(50, 25, 100, 50)
    assert abs(c[2] + 1) < 0.02 and abs(c[0]) < 0.02
    tl, br = cam.ray(0, 0, 100, 50), cam.ray(99, 49, 100, 50)
    assert tl[0] < 0 < br[0] and tl[1] > 0 > br[1]
    print("center", c, "\ntop-left", tl, "\nbottom-right", br)
