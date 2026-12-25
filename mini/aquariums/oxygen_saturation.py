"""Dissolved oxygen saturation of tank water from temperature and salinity (Benson-Krause style fit)."""


def do_saturation_mg_l(temp_c: float, salinity_ppt: float = 0.0) -> float:
    """Approximate saturated dissolved oxygen (mg/L) at sea level.

    Freshwater polynomial fit with a small linear salinity correction (~0.5% per ppt).
    """
    fresh = 14.652 - 0.41022 * temp_c + 0.007991 * temp_c ** 2 - 0.000077774 * temp_c ** 3
    return max(0.0, fresh * (1 - 0.0053 * salinity_ppt))


def altitude_factor(metres: float) -> float:
    """Fraction of sea-level saturation at altitude (pressure drops roughly 12% per km)."""
    return max(0.0, 1 - 0.12 * metres / 1000)


def risk(do_mg_l: float) -> str:
    """Plain-language fish risk class for a measured DO value."""
    if do_mg_l < 3:
        return "lethal for most fish"
    if do_mg_l < 5:
        return "stressful"
    if do_mg_l < 6.5:
        return "acceptable"
    return "healthy"


if __name__ == "__main__":
    for t in (18, 24, 28, 32):
        sat = do_saturation_mg_l(t)
        print(f"{t:>2} C fresh: {sat:5.2f} mg/L  marine(35ppt): {do_saturation_mg_l(t, 35):5.2f}  -> {risk(sat * 0.8)}")
    print("at 1500 m, 25 C:", round(do_saturation_mg_l(25) * altitude_factor(1500), 2), "mg/L")
