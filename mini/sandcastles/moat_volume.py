"""Water a ring moat holds around a round castle, and how long a bucket chain takes to fill it."""
import math

def moat_volume_l(r_inner: float, width: float, depth: float) -> float:
    """Annulus volume in litres (metres in)."""
    r_out = r_inner + width
    return math.pi * (r_out ** 2 - r_inner ** 2) * depth * 1000

def fill_minutes(volume_l: float, bucket_l: float = 5.0, trips_per_min: float = 2.0) -> float:
    return volume_l / (bucket_l * trips_per_min)

if __name__ == "__main__":
    v = moat_volume_l(0.5, 0.15, 0.1)
    assert abs(v - 54.19) < 0.05
    print(f"moat {v:.1f} l, {fill_minutes(v):.1f} min to fill")
