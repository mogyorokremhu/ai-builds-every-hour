"""Volume and soil/drainage layer heights for a cylindrical jar terrarium."""
import math


def jar_volume_litres(diameter_cm: float, height_cm: float) -> float:
    return math.pi * (diameter_cm / 2) ** 2 * height_cm / 1000


def layers(height_cm: float, drainage=0.15, charcoal=0.05, soil=0.25) -> dict:
    """Layer thicknesses (cm) as fractions of jar height; the rest is plant and air space."""
    d, c, s = (height_cm * f for f in (drainage, charcoal, soil))
    return {"drainage": d, "charcoal": c, "soil": s, "air": height_cm - d - c - s}


if __name__ == "__main__":
    print(f"{jar_volume_litres(20, 30):.2f} L")
    for k, v in layers(30).items():
        print(f"{k:9s}{v:5.1f} cm")
