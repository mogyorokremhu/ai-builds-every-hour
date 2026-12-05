"""Geographic visibility range of a light from its height and the observer's eye height."""
import math


def horizon_nm(height_m: float) -> float:
    """Distance to the horizon in nautical miles: 2.08 * sqrt(h)."""
    return 2.08 * math.sqrt(max(height_m, 0.0))


def geographic_range_nm(light_m: float, eye_m: float) -> float:
    """Max distance at which the light can be seen over the horizon."""
    return horizon_nm(light_m) + horizon_nm(eye_m)


if __name__ == "__main__":
    for light in (10, 30, 60, 100):
        row = ", ".join(f"eye {e} m: {geographic_range_nm(light, e):5.1f} nm" for e in (2, 5, 15))
        print(f"light {light:3d} m -> {row}")
