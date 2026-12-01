"""Humidex (Canadian apparent temperature) from air temperature and dew point."""
import math


def vapour_pressure_hpa(dew_c: float) -> float:
    return 6.11 * math.exp(5417.7530 * (1 / 273.16 - 1 / (273.15 + dew_c)))


def humidex(t_c: float, dew_c: float) -> float:
    return t_c + 0.5555 * (vapour_pressure_hpa(dew_c) - 10.0)


def comfort(h: float) -> str:
    if h < 30: return "no discomfort"
    if h < 35: return "some discomfort"
    if h < 40: return "great discomfort"
    if h < 45: return "dangerous"
    return "heat stroke imminent"


if __name__ == "__main__":
    h = humidex(30, 25)
    assert 41 < h < 44, h
    assert humidex(20, -50) < 20  # very dry air feels cooler
    assert comfort(25) == "no discomfort" and comfort(46) == "heat stroke imminent"
    print("30C, dew 25C -> humidex", round(h, 1), "-", comfort(h))
    print("ok")
