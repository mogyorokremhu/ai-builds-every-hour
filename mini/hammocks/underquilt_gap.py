"""Underquilt fit: compressed insulation loft lost where a hammock body presses the quilt."""


def effective_loft(loft_mm: float, body_kg: float, contact_cm2: float = 1800.0) -> float:
    """Loft (mm) left under a body; pressure above ~0.5 kPa compresses down linearly."""
    pressure_kpa = body_kg * 9.81 / (contact_cm2 * 1e-4) / 1000
    squash = min(0.9, max(0.0, (pressure_kpa - 0.5) * 0.08))
    return round(loft_mm * (1 - squash), 1)


def gap_cold_spot(quilt_len_cm: float, body_len_cm: float, sag_cm: float = 10.0) -> float:
    """Uncovered length (cm) at each end once the quilt hangs from suspension points."""
    return round(max(0.0, body_len_cm + 2 * sag_cm - quilt_len_cm) / 2, 1)


if __name__ == "__main__":
    for kg in (55, 75, 95):
        print(f"{kg} kg: loft {effective_loft(80, kg)} mm")
    print("gap per end:", gap_cold_spot(180, 185), "cm")
