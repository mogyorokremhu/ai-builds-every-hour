"""Fog risk at an airfield from temperature, dew point and wind.

Usage: python dew_point_fog.py [temp_c] [dew_point_c] [wind_kt]
"""
import sys


def fog_risk(temp: float, dew: float, wind_kt: float) -> str:
    """Rough risk level: small spread and light wind favour fog."""
    spread = temp - dew
    if spread <= 1.5 and wind_kt < 6:
        return "high"
    if spread <= 3 and wind_kt < 10:
        return "moderate"
    return "low"


def main() -> None:
    a = [float(x) for x in sys.argv[1:]]
    t, d, w = (a + [6.0, 5.0, 3.0][len(a):])[:3]
    print(f"spread {t - d:.1f} C, wind {w:.0f} kt -> fog risk {fog_risk(t, d, w)}")


if __name__ == "__main__":
    main()
