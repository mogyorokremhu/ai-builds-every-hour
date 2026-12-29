"""Ballast drop: how much water ballast must be released for an airship to climb at a given rate."""
import math


def climb_rate(excess_lift_n: float, rho_air: float = 1.225, area_m2: float = 400.0, cd: float = 0.06) -> float:
    """Steady climb speed (m/s) where vertical drag equals the excess lift."""
    if excess_lift_n <= 0:
        return 0.0
    return math.sqrt(2 * excess_lift_n / (rho_air * cd * area_m2))


def ballast_for_rate(target_ms: float, rho_air: float = 1.225, area_m2: float = 400.0, cd: float = 0.06) -> float:
    """Water mass (kg) to drop to reach `target_ms` climb from neutral buoyancy."""
    if target_ms < 0:
        raise ValueError("target_ms must be >= 0")
    return 0.5 * rho_air * cd * area_m2 * target_ms ** 2 / 9.81


if __name__ == "__main__":
    for v in (0.5, 1, 2, 3):
        m = ballast_for_rate(v)
        print(f"climb {v} m/s -> drop {m:.1f} kg (check {climb_rate(m * 9.81):.2f} m/s)")
