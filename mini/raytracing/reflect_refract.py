"""Reflection and refraction (Snell's law) vectors plus Schlick's Fresnel approximation."""
from __future__ import annotations
import math
from ray_math import dot, mul, norm, sub, add


def reflect(d, n):
    """Reflect direction d about unit normal n."""
    return sub(d, mul(n, 2 * dot(d, n)))


def refract(d, n, eta):
    """Refract unit d through surface with normal n; eta = n1/n2. None on total internal reflection."""
    cos_i = -dot(d, n)
    k = 1 - eta * eta * (1 - cos_i * cos_i)
    if k < 0:
        return None
    return add(mul(d, eta), mul(n, eta * cos_i - math.sqrt(k)))


def schlick(cos_i, n1, n2):
    """Schlick's approximation of reflectance."""
    r0 = ((n1 - n2) / (n1 + n2)) ** 2
    return r0 + (1 - r0) * (1 - cos_i) ** 5


if __name__ == "__main__":
    n = (0.0, 1.0, 0.0)
    d = norm((1.0, -1.0, 0.0))
    r = reflect(d, n)
    assert abs(r[0] - d[0]) < 1e-9 and abs(r[1] + d[1]) < 1e-9
    t = refract(d, n, 1 / 1.5)
    sin_t = math.hypot(t[0], t[2])
    assert abs(sin_t - math.sin(math.radians(45)) / 1.5) < 1e-9
    assert refract(norm((1.0, -0.2, 0.0)), n, 1.5) is None  # total internal reflection
    print("reflect:", r, "refract:", t)
    print("schlick glass @ normal: %.4f, @ grazing: %.4f" % (schlick(1.0, 1, 1.5), schlick(0.05, 1, 1.5)))
