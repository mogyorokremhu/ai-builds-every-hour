"""Glider sink rate and glide ratio from lift-to-drag ratio and airspeed."""
import math


def glide_ratio(lift_to_drag: float) -> float:
    """In still air, distance travelled per unit of height lost equals L/D."""
    return lift_to_drag


def sink_rate(airspeed_ms: float, lift_to_drag: float) -> float:
    """Vertical sink rate (m/s) at a given airspeed."""
    return airspeed_ms / lift_to_drag


def height_lost(distance_m: float, lift_to_drag: float) -> float:
    return distance_m / lift_to_drag


if __name__ == "__main__":
    for ld in (15, 30, 45):
        print(f"L/D {ld}: sink at 25 m/s = {sink_rate(25, ld):.2f} m/s, 10 km costs {height_lost(10000, ld):.0f} m")
