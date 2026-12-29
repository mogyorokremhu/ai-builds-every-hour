"""Fundamental frequency of a tuning fork prong (clamped-free beam)."""
import math

def fork_hz(length_m, thickness_m, youngs_pa=200e9, density=7800.0):
    """f = (1.875^2 / 2pi) * t/(2*sqrt(3)*L^2) * sqrt(E/rho) for a rectangular prong."""
    k = 1.875104 ** 2 / (2 * math.pi)
    return k * thickness_m / (2 * math.sqrt(3) * length_m ** 2) * math.sqrt(youngs_pa / density)

if __name__ == "__main__":
    for l_mm in (80, 100, 120):
        print(f"L={l_mm} mm, t=4 mm -> {fork_hz(l_mm / 1000, 0.004):.1f} Hz")
