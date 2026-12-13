"""Illuminance on the ground below a lantern hung at a given height (inverse-square + cosine)."""
import math


def lux(lumens: float, height_m: float, offset_m: float) -> float:
    """Lux at a point `offset_m` sideways from directly beneath an isotropic source."""
    d2 = height_m ** 2 + offset_m ** 2
    cos = height_m / math.sqrt(d2)
    return lumens / (4 * math.pi * d2) * cos


if __name__ == "__main__":
    for off in (0, 1, 2, 4):
        print(f"offset {off} m: {lux(100, 2.5, off):.2f} lx")
