"""Helium loss through envelope fabric: permeation leak, lift lost and days until trim is gone."""

HE_LIFT_KG_PER_M3 = 1.02  # approx. net lift of pure helium at sea level


def leak_volume_per_day(area_m2: float, permeability_l_m2_day: float) -> float:
    """Volume (m^3) of helium lost per day through `area_m2` of fabric."""
    if area_m2 <= 0 or permeability_l_m2_day < 0:
        raise ValueError("area > 0 and permeability >= 0")
    return area_m2 * permeability_l_m2_day / 1000.0


def lift_lost_per_day(area_m2: float, permeability_l_m2_day: float) -> float:
    """Lift (kg) lost per day."""
    return leak_volume_per_day(area_m2, permeability_l_m2_day) * HE_LIFT_KG_PER_M3


def days_until_grounded(spare_lift_kg: float, area_m2: float, permeability_l_m2_day: float) -> float:
    """Days until the spare lift is gone (inf if no leak)."""
    loss = lift_lost_per_day(area_m2, permeability_l_m2_day)
    return float("inf") if loss == 0 else spare_lift_kg / loss


if __name__ == "__main__":
    area = 1800.0
    for perm in (0.5, 2.0, 8.0):
        print(f"{perm:4.1f} L/m2/day: {lift_lost_per_day(area, perm):6.2f} kg/day, "
              f"grounded in {days_until_grounded(150, area, perm):7.1f} days")
