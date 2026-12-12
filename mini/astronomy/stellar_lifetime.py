"""Main-sequence lifetime of stars from their mass (t ~ 10 Gyr * M^-2.5)."""

SUN_LIFETIME_GYR = 10.0


def lifetime_gyr(mass_solar: float) -> float:
    """Approximate main-sequence lifetime in billions of years."""
    if mass_solar <= 0:
        raise ValueError("mass must be positive")
    return SUN_LIFETIME_GYR * mass_solar ** -2.5


def spectral_class(mass_solar: float) -> str:
    """Rough spectral class for a main-sequence star of the given mass."""
    for limit, name in ((16, "O"), (2.1, "B"), (1.4, "A"), (1.04, "F"), (0.8, "G"), (0.45, "K")):
        if mass_solar >= limit:
            return name
    return "M"


def main() -> None:
    print(f"{'mass (Msun)':>12} {'class':>6} {'lifetime (Gyr)':>16}")
    for m in (0.1, 0.5, 0.8, 1.0, 1.5, 3.0, 10.0, 40.0):
        print(f"{m:>12} {spectral_class(m):>6} {lifetime_gyr(m):>16.4g}")


if __name__ == "__main__":
    main()
