"""Wind chill (NWS/Environment Canada 2001 formula)."""


def wind_chill_c(t_c: float, wind_kmh: float) -> float:
    """Wind chill in C; valid for t <= 10 C and wind >= 4.8 km/h, else returns t_c."""
    if t_c > 10 or wind_kmh < 4.8:
        return t_c
    v = wind_kmh ** 0.16
    return 13.12 + 0.6215 * t_c - 11.37 * v + 0.3965 * t_c * v


def wind_chill_f(t_f: float, wind_mph: float) -> float:
    if t_f > 50 or wind_mph < 3:
        return t_f
    v = wind_mph ** 0.16
    return 35.74 + 0.6215 * t_f - 35.75 * v + 0.4275 * t_f * v


if __name__ == "__main__":
    assert abs(wind_chill_c(-10, 20) - (-17.9)) < 0.3
    assert abs(wind_chill_f(20, 15) - 6.2) < 0.3
    assert wind_chill_c(15, 30) == 15
    for w in (10, 30, 50):
        print(f"-10 C, {w} km/h ->", round(wind_chill_c(-10, w), 1), "C")
    print("ok")
