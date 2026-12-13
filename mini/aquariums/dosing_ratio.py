"""Fertiliser dosing: ppm added per dose and the dose for a target step."""


def ppm_added(dose_ml: float, solution_g_per_l: float, volume_l: float, fraction: float = 1.0) -> float:
    """mg/L of the nutrient added by a dose of solution (fraction = nutrient share of the salt)."""
    return dose_ml * solution_g_per_l * fraction / volume_l


def dose_for_target(target_ppm: float, solution_g_per_l: float, volume_l: float, fraction: float = 1.0) -> float:
    """ml of solution needed to raise the nutrient by target_ppm."""
    return target_ppm * volume_l / (solution_g_per_l * fraction)


if __name__ == "__main__":
    # KNO3 is about 61% nitrate
    print(f"5 ml of 50 g/L KNO3 in 100 L adds {ppm_added(5, 50, 100, 0.61):.2f} ppm NO3")
    print(f"To add 5 ppm NO3 in 100 L: {dose_for_target(5, 50, 100, 0.61):.1f} ml")
