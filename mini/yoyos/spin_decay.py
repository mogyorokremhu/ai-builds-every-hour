"""Spin decay: how fast a yo-yo's spin rate falls under bearing friction.

Usage: python spin_decay.py [rpm0] [torque_mNm] [inertia_gcm2]
"""
import sys


def spin_after(rpm0: float, torque_mnm: float, inertia_gcm2: float, t: float) -> float:
    """Spin (rpm) after t seconds of constant friction torque."""
    inertia = inertia_gcm2 * 1e-7          # g*cm^2 -> kg*m^2
    alpha = torque_mnm * 1e-3 / inertia    # rad/s^2
    omega = max(0.0, rpm0 * 2 * 3.141592653589793 / 60 - alpha * t)
    return omega * 60 / (2 * 3.141592653589793)


if __name__ == "__main__":
    rpm0 = float(sys.argv[1]) if len(sys.argv) > 1 else 3000
    tq = float(sys.argv[2]) if len(sys.argv) > 2 else 0.02
    inertia = float(sys.argv[3]) if len(sys.argv) > 3 else 800
    for t in range(0, 61, 10):
        print(f"t={t:2d}s  {spin_after(rpm0, tq, inertia, t):7.0f} rpm")
