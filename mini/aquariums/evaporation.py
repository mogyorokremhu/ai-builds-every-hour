"""Evaporation top-off: litres lost per week and salinity creep for saltwater tanks."""


def weekly_loss(surface_cm2: float, mm_per_day: float = 2.0) -> float:
    """Litres evaporated per week from an open surface."""
    return surface_cm2 * (mm_per_day / 10) * 7 / 1000


def salinity_after(salinity: float, volume_l: float, lost_l: float) -> float:
    """Salinity (ppt) if evaporated water is not topped off."""
    return salinity * volume_l / (volume_l - lost_l)


if __name__ == "__main__":
    lost = weekly_loss(60 * 30)
    print(f"60x30 cm surface loses {lost:.1f} L/week")
    print(f"35 ppt in 100 L becomes {salinity_after(35, 100, lost):.1f} ppt without top-off")
