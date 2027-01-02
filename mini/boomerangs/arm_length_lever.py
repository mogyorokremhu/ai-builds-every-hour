"""Tip speed and centripetal pull for a boomerang arm at a given spin."""
import math


def tip_speed(arm_m: float, spin_rps: float) -> float:
    """Rotational speed of the wing tip (m/s)."""
    return 2 * math.pi * arm_m * spin_rps


def tip_pull(mass_kg: float, arm_m: float, spin_rps: float) -> float:
    """Centripetal force (N) holding a tip mass on its circle."""
    return mass_kg * (2 * math.pi * spin_rps) ** 2 * arm_m


if __name__ == "__main__":
    print(f"tip speed {tip_speed(0.15, 10):.1f} m/s, pull {tip_pull(0.03, 0.15, 10):.1f} N")
