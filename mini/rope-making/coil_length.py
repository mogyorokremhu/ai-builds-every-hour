"""How much rope fits in a coil: estimate length from coil diameter and rope thickness."""
import math


def coil_length(rope_diameter_cm: float, outer_cm: float, inner_cm: float, layers: int = 1) -> float:
    """Approximate metres in a flat spiral coil (Archimedean) times the layer count."""
    area = math.pi * ((outer_cm / 2) ** 2 - (inner_cm / 2) ** 2)
    one_layer_cm = area / rope_diameter_cm
    return one_layer_cm * layers / 100


def coil_outer_diameter(rope_diameter_cm: float, length_m: float, inner_cm: float, layers: int = 1) -> float:
    """Outer diameter needed to coil a given length."""
    area = length_m * 100 * rope_diameter_cm / layers
    return 2 * math.sqrt(area / math.pi + (inner_cm / 2) ** 2)


if __name__ == "__main__":
    print(f"{coil_length(1.2, 40, 15, layers=3):.1f} m fits a 40 cm coil, 3 layers, 12 mm rope")
    print(f"{coil_outer_diameter(1.2, 50, 15):.1f} cm outer diameter for 50 m in one layer")
