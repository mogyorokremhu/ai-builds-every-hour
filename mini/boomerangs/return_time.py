"""Time for a boomerang to complete its circuit."""
import math


def return_time(radius_m: float, speed_ms: float, slowdown: float = 0.6) -> float:
    """Circumference over average speed (speed drops to `slowdown` of launch on average)."""
    return 2 * math.pi * radius_m / (speed_ms * slowdown)


if __name__ == "__main__":
    for r in (8, 12, 16):
        print(f"radius {r} m at 22 m/s: back after {return_time(r, 22):.1f} s")
