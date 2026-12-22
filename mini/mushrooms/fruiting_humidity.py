"""Relative humidity from dry/wet bulb temperatures, with a fruiting-room verdict.

Usage: python fruiting_humidity.py [dry_C] [wet_C]
"""
import math
import sys


def sat_vapour_kpa(t: float) -> float:
    """Tetens equation, saturation vapour pressure in kPa."""
    return 0.6108 * math.exp(17.27 * t / (t + 237.3))


def relative_humidity(dry: float, wet: float, pressure_kpa: float = 101.3) -> float:
    """Psychrometer RH (%) from dry- and wet-bulb temperatures in Celsius."""
    if wet > dry:
        raise ValueError("wet bulb cannot exceed dry bulb")
    e = sat_vapour_kpa(wet) - 0.00066 * (1 + 0.00115 * wet) * pressure_kpa * (dry - wet)
    return max(0.0, min(100.0, 100 * e / sat_vapour_kpa(dry)))


def verdict(rh: float) -> str:
    if rh < 80:
        return "too dry: pins will abort, mist more"
    if rh < 90:
        return "marginal: fine for caps maturing"
    if rh <= 95:
        return "good for fruiting"
    return "very wet: watch for bacterial blotch, add fresh air"


def main() -> None:
    dry = float(sys.argv[1]) if len(sys.argv) > 1 else 18.0
    wet = float(sys.argv[2]) if len(sys.argv) > 2 else 17.0
    rh = relative_humidity(dry, wet)
    print(f"dry {dry:g}C / wet {wet:g}C -> RH {rh:.0f}% ({verdict(rh)})")


if __name__ == "__main__":
    main()
