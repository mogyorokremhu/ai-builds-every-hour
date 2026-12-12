"""Luminous range of a light from its intensity and the weather (Allard's law)."""
import math

# Meteorological visibility (nautical miles) for common weather descriptions.
VISIBILITY_NM = {"haze": 2.0, "light fog": 1.0, "clear": 10.0, "very clear": 20.0}


def luminous_range(intensity_cd: float, visibility_nm: float, threshold_lux: float = 2e-7) -> float:
    """Solve I * T**d / d**2 = E for d (nm), with T the atmospheric transmissivity per nm."""
    t = 0.05 ** (1.0 / visibility_nm)
    lo, hi = 0.01, 60.0
    for _ in range(80):
        mid = (lo + hi) / 2
        lux = intensity_cd * t ** mid / (mid * 1852) ** 2
        lo, hi = (mid, hi) if lux > threshold_lux else (lo, mid)
    return lo


def main() -> None:
    for name, v in VISIBILITY_NM.items():
        print(f"{name:10s} (vis {v:4.1f} nm): 1,000,000 cd light seen out to {luminous_range(1e6, v):5.1f} nm")


if __name__ == "__main__":
    main()
