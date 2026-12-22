"""Star burn time: composition pellets burn at a rate set by diameter; estimate hang time."""

RATES_MM_PER_S = {"fast": 6.0, "medium": 3.5, "slow": 1.8, "glitter": 1.2}


def burn_time(diameter_mm: float, comp: str = "medium") -> float:
    """Seconds for a cylindrical star to burn through its radius (burns inward-out from the surface)."""
    if comp not in RATES_MM_PER_S:
        raise KeyError(f"unknown composition {comp!r}; choose from {sorted(RATES_MM_PER_S)}")
    return (diameter_mm / 2) / RATES_MM_PER_S[comp]


def diameter_for(seconds: float, comp: str = "medium") -> float:
    """Star diameter (mm) needed for a target hang time."""
    return 2 * seconds * RATES_MM_PER_S[comp]


if __name__ == "__main__":
    for c in RATES_MM_PER_S:
        print(f"{c:8s} 12 mm star: {burn_time(12, c):4.1f} s;  3 s needs {diameter_for(3, c):4.1f} mm")
