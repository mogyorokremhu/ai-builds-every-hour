"""Impact speed and energy when falling from stilt height."""
import math

G = 9.81


def impact_speed(height_m: float) -> float:
    return math.sqrt(2 * G * height_m)


def impact_energy(mass_kg: float, height_m: float) -> float:
    return mass_kg * G * height_m


if __name__ == "__main__":
    for h in (0.5, 1.0, 1.5, 2.5):
        print(f"fall from {h:.1f} m: {impact_speed(h):.1f} m/s, {impact_energy(70, h):.0f} J for 70 kg")
