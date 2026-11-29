"""Heat index (Rothfusz regression, NWS) in Fahrenheit/Celsius."""
import math


def heat_index_f(t_f: float, rh: float) -> float:
    """Apparent temperature in F for air temp t_f (F) and relative humidity rh (%)."""
    simple = 0.5 * (t_f + 61.0 + (t_f - 68.0) * 1.2 + rh * 0.094)
    if (simple + t_f) / 2 < 80:
        return simple
    hi = (-42.379 + 2.04901523 * t_f + 10.14333127 * rh - 0.22475541 * t_f * rh
          - 6.83783e-3 * t_f ** 2 - 5.481717e-2 * rh ** 2 + 1.22874e-3 * t_f ** 2 * rh
          + 8.5282e-4 * t_f * rh ** 2 - 1.99e-6 * t_f ** 2 * rh ** 2)
    if rh < 13 and 80 <= t_f <= 112:
        hi -= ((13 - rh) / 4) * math.sqrt((17 - abs(t_f - 95)) / 17)
    elif rh > 85 and 80 <= t_f <= 87:
        hi += ((rh - 85) / 10) * ((87 - t_f) / 5)
    return hi


def heat_index_c(t_c: float, rh: float) -> float:
    return (heat_index_f(t_c * 9 / 5 + 32, rh) - 32) * 5 / 9


if __name__ == "__main__":
    assert abs(heat_index_f(90, 70) - 105.9) < 0.6
    assert abs(heat_index_f(60, 50) - 58.5) < 1.0
    for t in (80, 90, 100):
        print(t, "F @60% ->", round(heat_index_f(t, 60), 1), "F")
    print("ok")
