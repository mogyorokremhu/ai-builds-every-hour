"""Drip-castle sand budget: cone volume per tower and how many fit a bucket of slurry."""
import math

def cone_volume_l(radius: float, height: float) -> float:
    return math.pi * radius ** 2 * height / 3 * 1000

def towers_per_bucket(bucket_l: float, radius: float, height: float) -> int:
    return int(bucket_l // cone_volume_l(radius, height))

if __name__ == "__main__":
    v = cone_volume_l(0.04, 0.12)
    assert abs(v - 0.201) < 0.001
    print(f"one tower {v:.3f} l; a 5 l bucket makes {towers_per_bucket(5, 0.04, 0.12)}")
