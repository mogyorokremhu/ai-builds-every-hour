"""Wing loading of a folded paper plane from sheet size and wing area fraction."""
GSM_COPY_PAPER = 80  # grams per square metre


def mass_g(width_m: float = 0.210, length_m: float = 0.297, gsm: float = GSM_COPY_PAPER) -> float:
    return width_m * length_m * gsm


def wing_loading(wing_fraction: float, **kw) -> float:
    """Grams per square metre of wing; wing_fraction is wing area / sheet area (0-1)."""
    sheet = kw.get("width_m", 0.210) * kw.get("length_m", 0.297)
    return mass_g(**kw) / (sheet * wing_fraction)


def main() -> None:
    assert abs(mass_g() - 4.9896) < 1e-3
    for frac in (0.3, 0.5, 0.7):
        print(f"wing fraction {frac:.1f}: {wing_loading(frac):6.1f} g/m^2")
    assert wing_loading(0.5) > wing_loading(0.7)


if __name__ == "__main__":
    main()
