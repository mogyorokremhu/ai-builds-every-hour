"""Return energy: energy needed to wind a yo-yo back up after a descent.

Usage: python return_energy.py [mass_g] [string_m] [spin_rpm]
"""
import sys
import math


def climb_energy(mass_g: float, height_m: float) -> float:
    """Potential energy (J) to lift the yo-yo back to the hand."""
    return mass_g * 1e-3 * 9.81 * height_m


def spin_energy(inertia_gcm2: float, rpm: float) -> float:
    """Rotational kinetic energy (J)."""
    w = rpm * 2 * math.pi / 60
    return 0.5 * inertia_gcm2 * 1e-7 * w * w


if __name__ == "__main__":
    m = float(sys.argv[1]) if len(sys.argv) > 1 else 65
    h = float(sys.argv[2]) if len(sys.argv) > 2 else 0.8
    rpm = float(sys.argv[3]) if len(sys.argv) > 3 else 3000
    print(f"climb {climb_energy(m, h):.3f} J, spin {spin_energy(800, rpm):.3f} J")
