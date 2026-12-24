"""Bobsled banked curve: lateral g-force and the speed at which a sled holds a line."""
import math


def lateral_g(speed_ms: float, radius_m: float) -> float:
    """Centripetal acceleration in g."""
    return speed_ms ** 2 / radius_m / 9.81


def ideal_bank_deg(speed_ms: float, radius_m: float) -> float:
    """Frictionless bank angle for a speed and radius."""
    return math.degrees(math.atan(speed_ms ** 2 / (radius_m * 9.81)))


def felt_g(speed_ms: float, radius_m: float, bank_deg: float) -> float:
    """Perceived load pressing into the seat, in g."""
    b = math.radians(bank_deg)
    a_c = speed_ms ** 2 / radius_m
    return (9.81 * math.cos(b) + a_c * math.sin(b)) / 9.81


if __name__ == "__main__":
    for kmh in (90, 110, 130):
        v = kmh / 3.6
        print(f"{kmh} km/h r=40 m: lateral {lateral_g(v, 40):.2f} g, bank {ideal_bank_deg(v, 40):.1f} deg, felt {felt_g(v, 40, 60):.2f} g")
