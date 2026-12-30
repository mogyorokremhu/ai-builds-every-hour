"""Best rotation speed of a wheel: rim speed about half to 0.8 of the water speed."""
import math


def rim_speed_target(kind: str, water_speed: float) -> float:
    """Target rim speed (m/s). Undershot wheels run near half the stream speed."""
    ratio = {"undershot": 0.5, "breastshot": 0.6, "overshot": 0.8}.get(kind, 0.6)
    return ratio * water_speed


def rpm(diameter_m: float, rim_speed: float) -> float:
    """Revolutions per minute for a wheel of given diameter."""
    return 60.0 * rim_speed / (math.pi * diameter_m)


if __name__ == "__main__":
    for d in (2.0, 4.0, 6.0):
        v = rim_speed_target("overshot", 2.5)
        print(f"overshot d={d:.0f} m, rim {v:.1f} m/s -> {rpm(d, v):.1f} rpm")
