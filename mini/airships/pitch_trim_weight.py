"""Ballast shift needed to trim an airship nose-up/down: moment balance about the centre of buoyancy."""
import math


def shift_mass(trim_deg: float, displaced_mass_kg: float, gm_m: float, arm_m: float) -> float:
    """Mass (kg) moved `arm_m` metres along the keel to hold `trim_deg` of pitch (restoring moment = M*g*GM*sin)."""
    if arm_m <= 0:
        raise ValueError("arm_m must be > 0")
    return displaced_mass_kg * gm_m * math.sin(math.radians(trim_deg)) / arm_m


if __name__ == "__main__":
    for deg in (1, 3, 5):
        print(f"{deg} deg -> move {shift_mass(deg, 20000, 2.5, 30):6.1f} kg over 30 m")
    assert abs(shift_mass(0, 1000, 2, 10)) < 1e-12
