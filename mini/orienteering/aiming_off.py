"""Aiming off: deliberately miss a linear feature to one side so you know which way to turn."""
import math


def aim_off_bearing(bearing: float, distance_m: float, offset_m: float) -> float:
    """Bearing to steer when aiming `offset_m` to the right (+) or left (-) of the target."""
    return (bearing + math.degrees(math.atan2(offset_m, distance_m))) % 360


def max_error_m(distance_m: float, bearing_error_deg: float) -> float:
    """Sideways drift after walking distance_m with a given compass error."""
    return distance_m * math.tan(math.radians(abs(bearing_error_deg)))


if __name__ == "__main__":
    print(f"steer {aim_off_bearing(90, 500, 50):.1f} deg")
    print(f"drift {max_error_m(500, 4):.1f} m")
    assert round(aim_off_bearing(0, 100, 100)) == 45
