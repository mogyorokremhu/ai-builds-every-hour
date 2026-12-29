"""Fuel burned over a leg while the hull gets lighter: weight-loss lift gain forces ballast/gas valving."""


def fuel_lift_gain(fuel_burn_kg: float) -> float:
    """Each kg of fuel burned is 1 kg of extra static lift (kg)."""
    return fuel_burn_kg


def valve_volume(fuel_burn_kg: float, lift_per_m3: float = 1.0) -> float:
    """Gas volume (m3) to valve to hold trim after burning fuel."""
    if lift_per_m3 <= 0:
        raise ValueError("lift_per_m3 must be > 0")
    return fuel_lift_gain(fuel_burn_kg) / lift_per_m3


def leg_burn(power_kw: float, hours: float, sfc_kg_per_kwh: float = 0.25) -> float:
    return power_kw * hours * sfc_kg_per_kwh


if __name__ == "__main__":
    for hrs in (2, 6, 12):
        b = leg_burn(300, hrs)
        print(f"{hrs} h: burn {b:.0f} kg, valve {valve_volume(b, 1.02):.0f} m3 of hydrogen")
