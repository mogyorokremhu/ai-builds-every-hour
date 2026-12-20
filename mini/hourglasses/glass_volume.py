"""Sand volume needed for a bulb modelled as a sphere cap plus cylinder, and the sand mass for a target time."""
import math


def bulb_volume_cm3(radius_cm: float, cylinder_cm: float) -> float:
    return math.pi * radius_cm ** 2 * cylinder_cm + 2 / 3 * math.pi * radius_cm ** 3


def sand_mass_g(minutes: float, neck_mm: float, density: float = 1.5, grain_mm: float = 0.2) -> float:
    d = (neck_mm - 1.4 * grain_mm) / 10
    return 0.58 * density * math.sqrt(981) * d ** 2.5 * minutes * 60


def fill_fraction(mass_g: float, radius_cm: float, cylinder_cm: float, density: float = 1.5) -> float:
    return mass_g / density / bulb_volume_cm3(radius_cm, cylinder_cm)


if __name__ == "__main__":
    m = sand_mass_g(3, 2.5)
    print(f"3 min through a 2.5 mm neck needs {m:.1f} g of sand")
    print(f"fills {fill_fraction(m, 2.5, 3) * 100:.0f}% of a 2.5 cm-radius bulb with a 3 cm cylinder")
