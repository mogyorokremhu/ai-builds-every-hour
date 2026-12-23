"""Clay weight needed to throw a cylinder or bowl of a given size."""
import math


def cylinder_clay_g(height_cm: float, diam_cm: float, wall_cm: float = 0.6, base_cm: float = 0.8,
                    density_g_cm3: float = 1.9) -> float:
    """Wet clay mass (g) for a straight-walled cylinder, with ~10% trimming allowance."""
    r = diam_cm / 2
    wall = math.pi * (r ** 2 - (r - wall_cm) ** 2) * max(height_cm - base_cm, 0)
    base = math.pi * r ** 2 * base_cm
    return (wall + base) * density_g_cm3 * 1.10


if __name__ == "__main__":
    print(f"Mug 10x8 cm: {cylinder_clay_g(10, 8):.0f} g of clay")
