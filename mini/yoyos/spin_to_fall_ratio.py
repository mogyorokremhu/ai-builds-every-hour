"""Ratio of rotational to translational kinetic energy at the bottom of a descent.

Usage: python spin_to_fall_ratio.py [axle_radius_mm] [yoyo_radius_mm]
"""
import sys


def energy_ratio(axle_r: float, body_r: float, k2: float = 0.5) -> float:
    """For a disc-like body (I = k2*m*R^2) unrolling on an axle, rotational/translational = k2*R^2/r^2."""
    return k2 * (body_r / axle_r) ** 2


def rotational_share(axle_r: float, body_r: float, k2: float = 0.5) -> float:
    ratio = energy_ratio(axle_r, body_r, k2)
    return ratio / (1 + ratio)


if __name__ == "__main__":
    a = float(sys.argv[1]) if len(sys.argv) > 1 else 3.0
    b = float(sys.argv[2]) if len(sys.argv) > 2 else 28.0
    print(f"ratio {energy_ratio(a, b):.1f}, rotational share {rotational_share(a, b) * 100:.1f}%")
