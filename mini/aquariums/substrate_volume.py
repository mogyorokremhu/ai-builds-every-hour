"""Substrate quantity for a planted tank: sloped bed volume, mass and bag count."""


def sloped_volume_l(length_cm: float, width_cm: float, front_cm: float, back_cm: float) -> float:
    """Litres of substrate when the bed slopes linearly from front depth to back depth."""
    return length_cm * width_cm * (front_cm + back_cm) / 2 / 1000


def mass_kg(volume_l: float, density_kg_l: float = 1.3) -> float:
    """Dry mass for a substrate of given bulk density (aquasoil ~0.8, sand ~1.6, gravel ~1.5)."""
    return volume_l * density_kg_l


def bags_needed(volume_l: float, bag_l: float = 9.0, waste: float = 0.1) -> int:
    """Whole bags for the volume plus a waste margin."""
    need = volume_l * (1 + waste)
    return int(-(-need // bag_l))


def slope_angle_deg(front_cm: float, back_cm: float, width_cm: float) -> float:
    """Slope angle of the bed surface from front to back."""
    import math
    return math.degrees(math.atan2(back_cm - front_cm, width_cm))


if __name__ == "__main__":
    v = sloped_volume_l(90, 45, 3, 8)
    print(f"90x45 tank, 3->8 cm slope: {v:.1f} L, {mass_kg(v, 0.8):.1f} kg aquasoil, "
          f"{bags_needed(v)} x 9 L bags, slope {slope_angle_deg(3, 8, 45):.1f} deg")
