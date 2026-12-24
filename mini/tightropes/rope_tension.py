"""Tension in a tightrope with a walker at mid-span (static, ideal rope)."""
import math


def tension(span_m: float, sag_m: float, mass_kg: float, g: float = 9.81) -> float:
    """Rope tension (N) with a point load at the middle: T = W / (2 sin a), a = rope angle at the load."""
    half = span_m / 2
    angle = math.atan2(sag_m, half)
    return mass_kg * g / (2 * math.sin(angle))


if __name__ == "__main__":
    for sag in (0.1, 0.25, 0.5, 1.0):
        print(f"span 20 m, sag {sag:4.2f} m, 70 kg -> {tension(20, sag, 70):8.0f} N")
