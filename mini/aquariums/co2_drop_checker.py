"""CO2 drop-checker colour from KH and target CO2 (planted tanks)."""

import math


def co2_ppm(ph: float, kh: float) -> float:
    """Dissolved CO2 (ppm) from pH and carbonate hardness (dKH)."""
    return 3 * kh * 10 ** (7 - ph)


def checker_ph(target_ppm: float, kh: float = 4.0) -> float:
    """pH the tank water sits at for a target CO2 level."""
    return 7 - math.log10(target_ppm / (3 * kh))


def colour(target_ppm: float, drop_kh: float = 4.0) -> str:
    """Colour of a bromothymol-blue drop checker (4 dKH reference solution)."""
    ph = checker_ph(target_ppm, drop_kh)
    if ph >= 7.2:
        return "blue (too little CO2)"
    if ph >= 6.8:
        return "green (about 30 ppm, good)"
    return "yellow (too much CO2)"


if __name__ == "__main__":
    for ppm in (10, 20, 30, 45):
        print(f"{ppm} ppm -> pH {checker_ph(ppm):.2f} -> {colour(ppm)}")
