"""Gyro stability: a spinning yo-yo resists tilt; estimate tilt rate from precession.

Usage: python gyro_stability.py [rpm] [inertia_gcm2] [tilt_torque_mNm]
"""
import sys
import math


def precession_rate(rpm: float, inertia_gcm2: float, tilt_torque_mnm: float) -> float:
    """Precession rate (rad/s) = torque / angular momentum."""
    L = inertia_gcm2 * 1e-7 * rpm * 2 * math.pi / 60
    return tilt_torque_mnm * 1e-3 / L


if __name__ == "__main__":
    rpm = float(sys.argv[1]) if len(sys.argv) > 1 else 3000
    inertia = float(sys.argv[2]) if len(sys.argv) > 2 else 800
    tq = float(sys.argv[3]) if len(sys.argv) > 3 else 0.5
    for r in (500, 1000, 2000, rpm, 6000):
        print(f"{r:5.0f} rpm -> precession {precession_rate(r, inertia, tq):6.3f} rad/s")
