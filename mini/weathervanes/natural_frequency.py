"""Small-angle oscillation of a weathervane: frequency rises with the square root of wind speed."""
import math

def natural_frequency(wind_ms: float, tail_area_m2: float, arm_m: float, inertia: float, rho: float = 1.2) -> float:
    """Undamped natural frequency in Hz (torque ~ k*theta with k = 0.5*rho*U^2*A*arm)."""
    k = 0.5 * rho * wind_ms ** 2 * tail_area_m2 * arm_m
    return math.sqrt(k / inertia) / (2 * math.pi)

def wind_for_frequency(freq_hz: float, tail_area_m2: float, arm_m: float, inertia: float, rho: float = 1.2) -> float:
    """Wind speed (m/s) that makes the vane oscillate at freq_hz."""
    return 2 * math.pi * freq_hz * math.sqrt(inertia / (0.5 * rho * tail_area_m2 * arm_m))

if __name__ == "__main__":
    for u in (2, 4, 8, 16):
        print(f"{u:2d} m/s -> {natural_frequency(u, 0.04, 0.3, 0.02):.2f} Hz")
