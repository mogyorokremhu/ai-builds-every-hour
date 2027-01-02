"""Warp tension ramp: how tension rises as the shed opens wider (simple linear-geometry model).

Usage: python loom_tension_ramp.py [warp_cm] [shed_cm]
"""
import math
import sys


def stretch_pct(warp_cm: float, shed_cm: float) -> float:
    """Extra length a thread must stretch when lifted shed_cm at its midpoint."""
    half = warp_cm / 2
    return (2 * math.hypot(half, shed_cm) / warp_cm - 1) * 100


if __name__ == "__main__":
    warp = float(sys.argv[1]) if len(sys.argv) > 1 else 100.0
    if len(sys.argv) > 2:
        shed = [float(sys.argv[2])]
    else:
        shed = [2, 4, 6, 8, 10]
    for s in shed:
        print(f"shed {s:>4.1f} cm -> {stretch_pct(warp, s):.3f}% stretch")
