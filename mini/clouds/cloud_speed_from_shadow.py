"""Cloud ground speed from the time its shadow takes to cross a known distance."""
import sys


def speed_ms(distance_m: float, seconds: float) -> float:
    """Metres per second."""
    if seconds <= 0:
        raise ValueError("time must be positive")
    return distance_m / seconds


def to_kmh(ms: float) -> float:
    return ms * 3.6


def beaufort(ms: float) -> int:
    """Beaufort force for a wind speed in m/s (cloud-level proxy)."""
    limits = [0.3, 1.6, 3.4, 5.5, 8.0, 10.8, 13.9, 17.2, 20.8, 24.5, 28.5, 32.7]
    return sum(ms >= x for x in limits)


if __name__ == "__main__":
    d = float(sys.argv[1]) if len(sys.argv) > 1 else 400.0
    s = float(sys.argv[2]) if len(sys.argv) > 2 else 50.0
    v = speed_ms(d, s)
    print(f"{v:.1f} m/s = {to_kmh(v):.0f} km/h, Beaufort {beaufort(v)}")
