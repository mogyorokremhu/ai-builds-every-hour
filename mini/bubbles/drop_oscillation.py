"""Rayleigh frequency of a small oscillating droplet/bubble: f = sqrt(8*gamma/(pi^2*rho*r^3)) for l=2 modes."""
import math

def rayleigh_freq(radius_m: float, gamma: float = 0.072, rho: float = 1000.0) -> float:
    """Fundamental (l=2) oscillation frequency in Hz of a water drop."""
    return math.sqrt(8 * gamma / (rho * radius_m ** 3)) / (2 * math.pi)

if __name__ == "__main__":
    for mm in (0.5, 1, 2, 5):
        print(f"r={mm} mm -> {rayleigh_freq(mm / 1000):7.1f} Hz")
    assert rayleigh_freq(0.001) > rayleigh_freq(0.002)
    assert abs(rayleigh_freq(0.002) / rayleigh_freq(0.001) - 2 ** -1.5) < 1e-9
    print("ok")
