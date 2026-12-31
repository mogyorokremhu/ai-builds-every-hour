"""Airship ascent rate under static heaviness/lightness with quadratic drag, and the valve time to stop climbing."""
import math


def terminal_climb_rate(excess_lift_n: float, rho: float, cd: float, area: float) -> float:
    """Steady vertical speed (m/s) where drag balances excess lift (negative = descending)."""
    k = 0.5 * rho * cd * area
    return math.copysign(math.sqrt(abs(excess_lift_n) / k), excess_lift_n)


def valve_time(excess_lift_kg: float, valve_kg_per_s: float) -> float:
    """Seconds of valving to remove the excess lift."""
    if valve_kg_per_s <= 0:
        raise ValueError("valve rate must be positive")
    return max(excess_lift_kg, 0.0) / valve_kg_per_s


if __name__ == "__main__":
    for kg in (20, 100, 300):
        n = kg * 9.81
        print(f"{kg:3d} kg light: climbs {terminal_climb_rate(n, 1.2, 0.05, 400):5.2f} m/s, "
              f"valve {valve_time(kg, 2.5):5.1f} s")
