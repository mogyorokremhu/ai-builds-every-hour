"""Turning circle of an airship from rudder deflection (simple kinematic estimate)."""
import math


def turn_radius(speed_ms: float, yaw_rate_deg_s: float) -> float:
    """Radius (m) of a steady turn at the given speed and yaw rate."""
    return speed_ms / math.radians(yaw_rate_deg_s)


def time_for_circle(speed_ms: float, radius_m: float) -> float:
    """Seconds to complete a full circle."""
    return 2 * math.pi * radius_m / speed_ms


if __name__ == "__main__":
    for rate in (0.5, 1, 2):
        r = turn_radius(20, rate)
        print(f"{rate} deg/s: radius {r:.0f} m, circle {time_for_circle(20, r):.0f} s")
