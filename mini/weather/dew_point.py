"""Dew point and cloud base from temperature and humidity (Magnus formula)."""
import math

A, B = 17.62, 243.12  # Magnus constants for water, C


def dew_point_c(t_c: float, rh: float) -> float:
    g = math.log(rh / 100.0) + A * t_c / (B + t_c)
    return B * g / (A - g)


def rel_humidity(t_c: float, dew_c: float) -> float:
    return 100.0 * math.exp(A * dew_c / (B + dew_c) - A * t_c / (B + t_c))


def cloud_base_m(t_c: float, dew_c: float) -> float:
    """Approximate convective cloud base height (m): 125 m per degree of spread."""
    return 125.0 * (t_c - dew_c)


if __name__ == "__main__":
    assert abs(dew_point_c(25, 60) - 16.7) < 0.2
    assert abs(dew_point_c(20, 100) - 20) < 1e-9
    d = dew_point_c(30, 40)
    assert abs(rel_humidity(30, d) - 40) < 1e-6
    print("dew point 25C/60% =", round(dew_point_c(25, 60), 1), "C")
    print("cloud base:", round(cloud_base_m(25, dew_point_c(25, 60))), "m")
    print("ok")
