"""Skin-friction drag of an airship hull from a flat-plate turbulent estimate."""
import math


def reynolds(length_m: float, airspeed_ms: float, nu: float = 1.46e-5) -> float:
    """Reynolds number along the hull (nu = kinematic viscosity of air, m^2/s)."""
    if length_m <= 0 or airspeed_ms <= 0:
        raise ValueError("length and airspeed must be > 0")
    return length_m * airspeed_ms / nu


def friction_coefficient(re: float) -> float:
    """Schlichting turbulent flat-plate skin-friction coefficient."""
    return 0.455 / math.log10(re) ** 2.58


def skin_drag(wetted_area_m2: float, length_m: float, airspeed_ms: float, rho: float = 1.225) -> float:
    """Friction drag force (N) on the wetted area."""
    cf = friction_coefficient(reynolds(length_m, airspeed_ms))
    return 0.5 * rho * airspeed_ms ** 2 * wetted_area_m2 * cf


if __name__ == "__main__":
    for v in (10, 20, 30):
        print(f"{v} m/s: Re={reynolds(60, v):.2e}, drag={skin_drag(1800, 60, v):.0f} N")
