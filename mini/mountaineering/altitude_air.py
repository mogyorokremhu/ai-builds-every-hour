"""Air pressure, usable oxygen and boiling point of water by altitude.

Uses the international standard atmosphere barometric formula (troposphere).
"""
from __future__ import annotations

import math

SEA_LEVEL_KPA = 101.325
O2_FRACTION = 0.2095


def pressure_kpa(altitude_m: float) -> float:
    """Standard-atmosphere pressure in kPa at the given altitude."""
    return SEA_LEVEL_KPA * (1.0 - 2.25577e-5 * altitude_m) ** 5.25588


def effective_oxygen_pct(altitude_m: float) -> float:
    """Oxygen as an equivalent sea-level percentage (what your lungs 'feel')."""
    return O2_FRACTION * 100.0 * pressure_kpa(altitude_m) / SEA_LEVEL_KPA


def boiling_point_c(altitude_m: float) -> float:
    """Boiling point of water in Celsius via Clausius-Clapeyron."""
    latent = 40650.0  # J/mol
    gas = 8.314
    p_ratio = pressure_kpa(altitude_m) / SEA_LEVEL_KPA
    inv_t = 1.0 / 373.15 - gas * math.log(p_ratio) / latent
    return 1.0 / inv_t - 273.15


def main() -> None:
    print("alt (m)  kPa    O2 eq %  boil C")
    for alt in (0, 1000, 2500, 4000, 5500, 8000, 8849):
        print(f"{alt:>7} {pressure_kpa(alt):>6.1f} {effective_oxygen_pct(alt):>8.1f} {boiling_point_c(alt):>7.1f}")


if __name__ == "__main__":
    main()
