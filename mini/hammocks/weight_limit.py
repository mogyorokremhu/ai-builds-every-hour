"""Hammock safe working load from rope rating, sag angle and safety factor. Run: python weight_limit.py [rating_N]."""
import math
import sys


def max_load_kg(rope_rating_n: float, angle_deg: float, safety_factor: float = 5.0) -> float:
    """Max occupant mass (kg) so each rope stays under rating/safety_factor."""
    if not 0 < angle_deg <= 90:
        raise ValueError("angle must be in (0, 90]")
    return 2 * math.sin(math.radians(angle_deg)) * rope_rating_n / safety_factor / 9.81


if __name__ == "__main__":
    r = float(sys.argv[1]) if len(sys.argv) > 1 else 8000
    for a in (5, 10, 20, 30):
        print(f"rating {r:.0f} N at {a:>2} deg: {max_load_kg(r, a):6.0f} kg")
