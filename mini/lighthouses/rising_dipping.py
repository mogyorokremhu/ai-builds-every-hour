"""When a light rises over or dips below the horizon as a ship approaches."""
import math


def horizon_nm(height_m: float) -> float:
    """Distance to the horizon in nautical miles (standard refraction)."""
    return 2.08 * math.sqrt(height_m)


def dipping_distance(light_height_m: float, eye_height_m: float) -> float:
    """Range at which the light is just on the horizon."""
    return horizon_nm(light_height_m) + horizon_nm(eye_height_m)


def sighted_status(distance_nm: float, light_m: float, eye_m: float) -> str:
    d = dipping_distance(light_m, eye_m)
    if distance_nm > d:
        return "below the horizon (loom only)"
    return "visible" if distance_nm < d - 0.05 else "just rising/dipping"


def main() -> None:
    light, eye = 60.0, 4.0
    print(f"light {light} m, eye {eye} m: dipping distance {dipping_distance(light, eye):.1f} nm")
    for d in (20, 18, 15, 10):
        print(f"  at {d:2d} nm: {sighted_status(d, light, eye)}")


if __name__ == "__main__":
    main()
