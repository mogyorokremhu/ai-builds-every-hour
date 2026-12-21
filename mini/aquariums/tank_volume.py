"""Tank volume: gross and real water volume for box, bow-front and cylinder tanks."""
import math


def box_litres(length_cm: float, width_cm: float, height_cm: float) -> float:
    """Gross volume of a rectangular tank in litres."""
    return length_cm * width_cm * height_cm / 1000


def cylinder_litres(diameter_cm: float, height_cm: float) -> float:
    """Gross volume of a cylindrical tank in litres."""
    return math.pi * (diameter_cm / 2) ** 2 * height_cm / 1000


def real_volume(gross_l: float, fill_ratio: float = 0.9, substrate_l: float = 0.0, decor_l: float = 0.0) -> float:
    """Water actually in the tank: gross volume below the waterline minus substrate and decor."""
    return max(0.0, gross_l * fill_ratio - substrate_l - decor_l)


def substrate_litres(length_cm: float, width_cm: float, depth_cm: float) -> float:
    """Volume of a substrate layer (about 40% of it is water-filled pore space, ignored here)."""
    return box_litres(length_cm, width_cm, depth_cm)


if __name__ == "__main__":
    gross = box_litres(60, 30, 36)
    print(f"60x30x36 cm gross: {gross:.1f} L")
    print(f"Real water with 5 cm substrate and 4 L decor: {real_volume(gross, 0.92, substrate_litres(60, 30, 5), 4):.1f} L")
    print(f"30 cm x 40 cm cylinder: {cylinder_litres(30, 40):.1f} L")
