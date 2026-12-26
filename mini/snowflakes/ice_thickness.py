"""Stefan's law for lake-ice growth: thickness h = sqrt(2*k*S/(rho*L)) where S = freezing degree-seconds.

Usage: python ice_thickness.py [air_temp_C] [days]
"""
import sys

K_ICE = 2.2        # W/m/K thermal conductivity of ice
RHO = 917.0        # kg/m^3
LATENT = 3.34e5    # J/kg


def thickness_m(air_c: float, days: float) -> float:
    """Ice thickness in metres after `days` of steady air temperature below 0 C."""
    if air_c >= 0 or days <= 0:
        return 0.0
    s = -air_c * days * 86400.0
    return (2 * K_ICE * s / (RHO * LATENT)) ** 0.5


def safe_use(h_m: float) -> str:
    cm = h_m * 100
    if cm < 10: return "stay off"
    if cm < 15: return "walking"
    if cm < 20: return "skating / ice fishing"
    return "snowmobile"


if __name__ == "__main__":
    t = float(sys.argv[1]) if len(sys.argv) > 1 else -8.0
    n = int(sys.argv[2]) if len(sys.argv) > 2 else 14
    for d in range(1, n + 1):
        h = thickness_m(t, d)
        print(f"day {d:2d}: {h*100:5.1f} cm  {'#' * int(h * 100)}  {safe_use(h)}")
