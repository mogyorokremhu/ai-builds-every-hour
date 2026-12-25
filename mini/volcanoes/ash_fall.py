"""Ash deposit thickness downwind of a vent using an exponential thinning model."""
import math


def thickness_cm(t0_cm: float, distance_km: float, half_distance_km: float) -> float:
    """Deposit thickness after `distance_km`, halving every `half_distance_km`."""
    return t0_cm * 0.5 ** (distance_km / half_distance_km)


def distance_for_thickness(t0_cm: float, target_cm: float, half_distance_km: float) -> float:
    """Distance (km) at which the deposit thins to `target_cm`."""
    if target_cm >= t0_cm:
        return 0.0
    return half_distance_km * math.log2(t0_cm / target_cm)


def roof_load_kpa(thick_cm: float, density: float = 1000.0, wet: bool = False) -> float:
    """Load on a flat roof in kPa; wet ash is roughly 50% heavier."""
    d = density * (1.5 if wet else 1.0)
    return d * 9.81 * thick_cm / 100 / 1000


if __name__ == "__main__":
    for km in (5, 10, 20, 40):
        t = thickness_cm(40, km, 10)
        print(f"{km:3d} km: {t:6.2f} cm  dry load {roof_load_kpa(t):.2f} kPa  wet {roof_load_kpa(t, wet=True):.2f} kPa")
    assert abs(distance_for_thickness(40, 10, 10) - 20) < 1e-9
    assert abs(thickness_cm(40, 10, 10) - 20) < 1e-9
