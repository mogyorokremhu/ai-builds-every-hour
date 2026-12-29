"""Mooring-mast load: wind force on a moored airship and the cable tension to hold it."""
import math


def wind_force(v_ms: float, area_m2: float = 400.0, cd: float = 0.05, rho: float = 1.225) -> float:
    """Drag force (N) of wind on the hull."""
    return 0.5 * rho * cd * area_m2 * v_ms ** 2


def cable_tension(v_ms: float, cable_angle_deg: float = 30.0, **kw) -> float:
    """Tension (N) in a mast cable inclined at the given angle to the horizontal."""
    return wind_force(v_ms, **kw) / math.cos(math.radians(cable_angle_deg))


if __name__ == "__main__":
    for v in (5, 10, 15, 20):
        print(f"{v} m/s: force {wind_force(v):.0f} N, tension {cable_tension(v):.0f} N")
