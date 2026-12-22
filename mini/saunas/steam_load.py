"""Loyly: relative humidity after throwing water on hot stones (approximate)."""
import math


def sat_vapor_g_m3(temp_c: float) -> float:
    """Saturation vapor density (g/m3) via the Magnus formula."""
    p_hpa = 6.112 * math.exp(17.62 * temp_c / (243.12 + temp_c))
    return 216.7 * p_hpa / (temp_c + 273.15)


def humidity_after(volume_m3: float, temp_c: float, ladle_ml: float,
                   start_rh: float = 0.1, evaporated: float = 0.6) -> float:
    """Relative humidity (0-1) after one ladle; `evaporated` is the share that stays as vapor."""
    cap = sat_vapor_g_m3(temp_c) * volume_m3
    now = start_rh * cap + ladle_ml * evaporated
    return min(1.0, now / cap)


if __name__ == "__main__":
    for ladles in range(4):
        rh = humidity_after(8.8, 80, 200 * ladles)
        print(f"{ladles} ladles (200 ml): {rh * 100:.0f}% RH")
