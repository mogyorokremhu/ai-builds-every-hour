"""Spin-up time of a rotor: how long a constant net torque takes to reach a target RPM."""
import math


def blade_inertia(mass_kg: float, length_m: float, hub_radius_m: float = 0.0) -> float:
    """Slender-rod inertia of one blade about the hub axis."""
    r1, r2 = hub_radius_m, hub_radius_m + length_m
    return mass_kg * (r1 * r1 + r1 * r2 + r2 * r2) / 3


def spinup_time(inertia: float, torque_nm: float, rpm: float) -> float:
    omega = rpm * 2 * math.pi / 60
    return inertia * omega / torque_nm


if __name__ == "__main__":
    j = 3 * blade_inertia(600, 25, 1.5)
    print(f"rotor inertia {j:,.0f} kg m2")
    for torque in (20_000, 50_000, 100_000):
        print(f"torque {torque:>7} Nm -> 15 rpm in {spinup_time(j, torque, 15):6.1f} s")
    assert abs(blade_inertia(3, 1.0) - 1.0) < 1e-9
    assert spinup_time(10, 5, 60 / (2 * math.pi)) == 2.0
    print("ok")
