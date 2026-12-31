"""Crustose lichen radial growth: estimate thallus diameter from age (lichenometry)."""

def diameter_mm(age_years: float, rate_mm_per_year: float = 0.5, lag_years: float = 10.0) -> float:
    """Diameter after a colonisation lag, growing linearly (rate is radial; diameter = 2 x radius)."""
    return max(0.0, 2 * rate_mm_per_year * (age_years - lag_years))

def age_years(diameter: float, rate_mm_per_year: float = 0.5, lag_years: float = 10.0) -> float:
    """Invert diameter_mm to date a surface."""
    return diameter / (2 * rate_mm_per_year) + lag_years

if __name__ == "__main__":
    assert diameter_mm(5) == 0
    assert abs(age_years(diameter_mm(60)) - 60) < 1e-9
    for a in (20, 50, 100):
        print(f"{a:>4} yr -> {diameter_mm(a):6.1f} mm")
    print("a 45 mm thallus dates to", age_years(45), "years")
