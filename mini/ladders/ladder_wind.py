"""Wind load on a leaning ladder: extra torque about the foot and the friction it demands."""
import math


def wind_torque(length_m: float, angle_deg: float, wind_ms: float, width_m: float = 0.4, cd: float = 1.2) -> float:
    """Torque (N*m) about the foot from wind blowing normal to the ladder plane (air 1.2 kg/m3)."""
    force = 0.5 * 1.2 * wind_ms**2 * cd * length_m * width_m * 0.3  # ~30% solidity
    return force * length_m / 2


def extra_friction(length_m: float, angle_deg: float, wind_ms: float, mass_kg: float = 90) -> float:
    """Approximate extra friction coefficient needed to resist the wind pushing the ladder sideways."""
    force = wind_torque(length_m, angle_deg, wind_ms) / (length_m / 2)
    return force / (mass_kg * 9.81)


if __name__ == "__main__":
    for w in (5, 10, 15, 20):
        print(f"{w:2d} m/s: torque {wind_torque(5, 75, w):6.1f} N*m, extra mu {extra_friction(5, 75, w):.3f}")
