"""Rough charcoal budget for heating steel stock to forging heat."""


def energy_needed_mj(mass_kg: float, t_start: float = 20, t_end: float = 1100, cp: float = 0.49) -> float:
    """MJ to heat steel (cp in kJ/kg/K)."""
    return mass_kg * cp * (t_end - t_start) / 1000


def charcoal_kg(mass_kg: float, efficiency: float = 0.08, heating_value_mj: float = 29.0) -> float:
    """Charcoal burned given a (low) forge efficiency."""
    return energy_needed_mj(mass_kg) / (efficiency * heating_value_mj)


if __name__ == "__main__":
    for m in (0.5, 1, 3):
        print(f"{m:4} kg bar: {energy_needed_mj(m):.2f} MJ, ~{charcoal_kg(m):.2f} kg charcoal")
