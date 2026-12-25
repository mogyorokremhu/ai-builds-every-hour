"""Newtonian cooling of a hot blade in a quench bath."""
import math


def blade_temp(t0: float, bath: float, k: float, seconds: float) -> float:
    """Temperature after `seconds` with cooling constant k (1/s)."""
    return bath + (t0 - bath) * math.exp(-k * seconds)


def time_to(t0: float, bath: float, k: float, target: float) -> float:
    """Seconds to cool from t0 to target (target must lie between bath and t0)."""
    if not bath < target <= t0:
        raise ValueError("target must be between bath and start temperature")
    return math.log((t0 - bath) / (target - bath)) / k


if __name__ == "__main__":
    # Steel from 800C through the pearlite nose (~550C) in oil vs water.
    for name, k in (("water", 0.9), ("oil", 0.35), ("air", 0.02)):
        print(f"{name:5} 800C -> 550C in {time_to(800, 25, k, 550):6.1f} s")
