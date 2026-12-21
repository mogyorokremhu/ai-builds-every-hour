"""Fog likelihood from temperature-dew spread, wind speed and humidity."""


def fog_risk(temp_c: float, dew_c: float, wind_kmh: float, rh_pct: float) -> str:
    spread = temp_c - dew_c
    score = 0
    score += 2 if spread <= 1 else 1 if spread <= 2.5 else 0
    score += 1 if wind_kmh < 10 else 0
    score += 1 if rh_pct >= 95 else 0
    return ["none", "low", "moderate", "high", "very high"][score]


if __name__ == "__main__":
    print(fog_risk(5, 4.5, 3, 97))
    assert fog_risk(20, 5, 30, 40) == "none"
