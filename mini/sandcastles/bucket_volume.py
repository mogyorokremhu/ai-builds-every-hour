"""Volume and sand mass of tapered buckets (frustums) and how many turrets one pile makes."""
import math

def frustum_volume(r_top: float, r_bottom: float, h: float) -> float:
    return math.pi * h * (r_top ** 2 + r_top * r_bottom + r_bottom ** 2) / 3

def sand_mass_kg(volume_l: float, packing: float = 1.6) -> float:
    """Packed wet sand ~1.6 kg per litre."""
    return volume_l * packing

def turrets_from_pile(pile_l: float, r_top: float, r_bottom: float, h: float) -> int:
    v_l = frustum_volume(r_top, r_bottom, h) * 1000  # m^3 -> l
    return int(pile_l // v_l)

if __name__ == "__main__":
    r_top, r_bot, h = 0.05, 0.035, 0.09
    v = frustum_volume(r_top, r_bot, h) * 1000
    print(f"bucket {v:.2f} l, {sand_mass_kg(v):.2f} kg sand")
    print("turrets from a 40 l pile:", turrets_from_pile(40, r_top, r_bot, h))
