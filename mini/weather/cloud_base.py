"""Cloud base height from surface temperature and dew point (spread method)."""


def cloud_base_m(temp_c: float, dew_c: float) -> float:
    """Lifting condensation level approx: 125 m per degree C of spread."""
    if dew_c > temp_c:
        raise ValueError("dew point cannot exceed temperature")
    return 125.0 * (temp_c - dew_c)


def cloud_base_ft(temp_c: float, dew_c: float) -> float:
    return cloud_base_m(temp_c, dew_c) * 3.28084


if __name__ == "__main__":
    print(f"{cloud_base_m(20, 12):.0f} m")
    assert cloud_base_m(15, 15) == 0
