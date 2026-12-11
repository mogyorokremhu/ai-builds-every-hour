"""Tip-speed ratio and rotor RPM for a windmill."""
import math


def rpm_for_tsr(tsr: float, wind_ms: float, radius_m: float) -> float:
    """Rotor speed in RPM that gives the target tip-speed ratio."""
    return tsr * wind_ms / radius_m * 60 / (2 * math.pi)


def tip_speed(rpm: float, radius_m: float) -> float:
    """Blade-tip speed in m/s."""
    return rpm * 2 * math.pi / 60 * radius_m


if __name__ == "__main__":
    for blades, tsr in ((3, 7), (2, 9), (6, 3), (12, 1.5)):
        rpm = rpm_for_tsr(tsr, 8, 30)
        print(f"{blades:>2} blades  TSR {tsr:>4}: {rpm:5.1f} rpm, tip {tip_speed(rpm, 30):5.1f} m/s")
