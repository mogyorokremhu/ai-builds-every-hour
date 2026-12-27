"""Max stable wall height of a sandcastle from moisture: wet sand holds steeper walls."""
import math

def cohesion_kpa(water_pct: float) -> float:
    """Toy capillary cohesion: peaks near 8% water, vanishes when dry or saturated."""
    w = max(0.0, min(water_pct, 20.0))
    return 6.0 * math.exp(-((w - 8.0) ** 2) / 18.0) * (w / 8.0 if w < 8 else 1.0)

def max_vertical_height(water_pct: float, unit_weight_kn_m3: float = 16.0, phi_deg: float = 33.0) -> float:
    """Classic cut height Hc = 4c/(g) * tan(45 + phi/2)."""
    c = cohesion_kpa(water_pct)
    return 4 * c / unit_weight_kn_m3 * math.tan(math.radians(45 + phi_deg / 2))

if __name__ == "__main__":
    for w in (0, 2, 4, 6, 8, 10, 14, 20):
        print(f"water {w:>2}%  cohesion {cohesion_kpa(w):4.2f} kPa  max wall {max_vertical_height(w) * 100:5.1f} cm")
