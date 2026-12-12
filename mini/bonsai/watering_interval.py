"""Estimate days between waterings for a bonsai from pot volume, season and species thirst."""
import sys

SEASON = {"spring": 1.0, "summer": 1.6, "autumn": 0.8, "winter": 0.4}
SPECIES = {"juniper": 0.8, "pine": 0.7, "maple": 1.3, "ficus": 1.0, "elm": 1.1}


def days_between(volume_ml: float, season: str, species: str) -> float:
    """Bigger pots hold water longer; thirsty seasons and species shorten the interval."""
    base = volume_ml / 250.0  # ~1 day per 250 ml of soil
    return max(0.5, base / (SEASON[season] * SPECIES[species]))


if __name__ == "__main__":
    vol = float(sys.argv[1]) if len(sys.argv) > 1 else 600
    for sp in SPECIES:
        row = "  ".join(f"{s}:{days_between(vol, s, sp):4.1f}d" for s in SEASON)
        print(f"{sp:8} {row}")
