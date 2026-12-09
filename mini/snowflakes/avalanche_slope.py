"""Infinite-slope avalanche check: factor of safety for a slab on a weak layer.

Usage: python avalanche_slope.py [slope_deg]
"""
import math
import sys


def safety_factor(slope_deg: float, slab_cm: float, rho: float = 250.0, cohesion_pa: float = 300.0, phi_deg: float = 30.0) -> float:
    """FS = resisting / driving shear stress (FS < 1 means the slab releases)."""
    g = 9.81
    th = math.radians(slope_deg)
    normal = rho * g * (slab_cm / 100) * math.cos(th) ** 2
    shear = rho * g * (slab_cm / 100) * math.sin(th) * math.cos(th)
    return (cohesion_pa + normal * math.tan(math.radians(phi_deg))) / shear


def critical_slope(slab_cm: float, **kw) -> float:
    """Bisect for the angle where FS crosses 1."""
    lo, hi = 1.0, 89.0
    for _ in range(60):
        mid = (lo + hi) / 2
        lo, hi = (mid, hi) if safety_factor(mid, slab_cm, **kw) > 1 else (lo, mid)
    return lo


if __name__ == '__main__':
    angle = float(sys.argv[1]) if len(sys.argv) > 1 else 38.0
    for depth in (20, 50, 100, 150):
        print(f'{depth:3d} cm slab: FS at {angle:.0f} deg = {safety_factor(angle, depth):.2f}, critical angle {critical_slope(depth):.1f} deg')
    assert critical_slope(100) < critical_slope(20), 'deeper slabs fail at gentler angles'
