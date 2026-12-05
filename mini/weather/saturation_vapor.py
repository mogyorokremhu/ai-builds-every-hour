"""Saturation vapor pressure (Tetens) and mixing ratio."""
import math


def sat_vapor_pressure(t_c: float) -> float:
    """Saturation vapor pressure in hPa at temperature t_c (Celsius)."""
    return 6.1078 * math.exp(17.27 * t_c / (t_c + 237.3))


def mixing_ratio(t_c: float, rh: float, pressure_hpa: float = 1013.25) -> float:
    """Water vapor mixing ratio in g/kg at relative humidity rh (0-100)."""
    e = sat_vapor_pressure(t_c) * rh / 100.0
    return 622.0 * e / (pressure_hpa - e)


if __name__ == "__main__":
    assert abs(sat_vapor_pressure(20) - 23.4) < 0.3
    assert abs(sat_vapor_pressure(0) - 6.11) < 0.05
    assert 13 < mixing_ratio(25, 70) < 14.5
    for t in (-10, 0, 10, 20, 30):
        print(f"{t:>4} C  es={sat_vapor_pressure(t):6.2f} hPa  w(100%)={mixing_ratio(t, 100):6.2f} g/kg")
