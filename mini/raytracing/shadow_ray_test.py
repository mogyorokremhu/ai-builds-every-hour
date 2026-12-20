"""Shadow-ray occlusion check: is a point lit, or does a sphere block the light?"""
from __future__ import annotations
import math


def blocked(p, light, center, radius) -> bool:
    """True when the segment p -> light passes through the sphere."""
    d = [light[i] - p[i] for i in range(3)]
    dist = math.sqrt(sum(c * c for c in d))
    d = [c / dist for c in d]
    oc = [p[i] - center[i] for i in range(3)]
    b = sum(oc[i] * d[i] for i in range(3))
    c = sum(v * v for v in oc) - radius * radius
    disc = b * b - c
    if disc < 0:
        return False
    t = -b - math.sqrt(disc)
    if t < 1e-6:
        t = -b + math.sqrt(disc)
    return 1e-6 < t < dist


if __name__ == "__main__":
    sphere = ((0, 1, 0), 1.0)
    light = (0, 5, 0)
    assert blocked((0, -0.5, 0), light, *sphere)       # directly under the ball
    assert not blocked((4, 0, 0), light, *sphere)      # far to the side
    assert not blocked((0, 3, 0), light, *sphere)      # above the ball, light is overhead
    for x in range(-4, 5):
        print(f"x={x:+d}:", "shadow" if blocked((x, 0, 0), light, *sphere) else "lit")
