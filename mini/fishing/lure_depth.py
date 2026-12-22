"""Estimate how deep a trolled lure runs from line out, speed and lure dive rating."""
import math

def depth_m(line_out_m: float, speed_kmh: float, dive_rating_m: float) -> float:
    """Crude model: line angle flattens with speed; the lure never exceeds its dive rating."""
    angle = math.atan2(dive_rating_m, max(line_out_m, 0.1) * (1 + speed_kmh / 4))
    return round(min(dive_rating_m, line_out_m * math.sin(angle)), 2)

if __name__ == "__main__":
    for out in (10, 25, 50):
        print(f"{out} m out at 3 km/h, 3 m diver ->", depth_m(out, 3, 3.0), "m")
