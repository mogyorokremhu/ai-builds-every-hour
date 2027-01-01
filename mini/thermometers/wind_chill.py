"""Wind chill (North American index) from air temperature and wind speed."""
import sys


def wind_chill(t_c: float, v_kmh: float) -> float:
    """Valid for t <= 10 C and wind >= 4.8 km/h; otherwise returns the air temperature."""
    if t_c > 10 or v_kmh < 4.8:
        return t_c
    p = v_kmh ** 0.16
    return 13.12 + 0.6215 * t_c - 11.37 * p + 0.3965 * t_c * p


if __name__ == "__main__":
    t = float(sys.argv[1]) if len(sys.argv) > 1 else -10.0
    v = float(sys.argv[2]) if len(sys.argv) > 2 else 30.0
    print(f"{t} C at {v} km/h feels like {wind_chill(t, v):.1f} C")
    assert abs(wind_chill(-10, 30) - (-19.5)) < 0.3
