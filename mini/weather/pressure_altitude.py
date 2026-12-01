"""ICAO standard atmosphere (troposphere): pressure <-> altitude, sea-level reduction."""
P0 = 1013.25   # hPa
T0 = 288.15    # K
L = 0.0065     # K/m
EXP = 5.2559   # g*M/(R*L)


def pressure_at(alt_m: float, p0: float = P0) -> float:
    return p0 * (1 - L * alt_m / T0) ** EXP


def altitude_for(p_hpa: float, p0: float = P0) -> float:
    return T0 / L * (1 - (p_hpa / p0) ** (1 / EXP))


def sea_level_pressure(p_station: float, alt_m: float) -> float:
    return p_station / (1 - L * alt_m / T0) ** EXP


if __name__ == "__main__":
    assert abs(pressure_at(0) - 1013.25) < 1e-9
    assert abs(pressure_at(1000) - 898.7) < 0.5
    assert abs(altitude_for(pressure_at(3000)) - 3000) < 1e-6
    assert abs(sea_level_pressure(pressure_at(500), 500) - P0) < 1e-6
    print("1000 m ->", round(pressure_at(1000), 1), "hPa; 850 hPa ->", round(altitude_for(850)), "m")
    print("ok")
