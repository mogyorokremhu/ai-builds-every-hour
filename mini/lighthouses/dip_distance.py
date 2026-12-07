"""Distance off a lighthouse from the vertical sextant angle."""
import math

R = 6371000.0


def distance_from_angle(light_height_m: float, angle_deg: float, eye_m: float = 3.0) -> float:
    """Flat-sea approximation: distance in metres from the angle between top and waterline."""
    return (light_height_m - eye_m) / math.tan(math.radians(angle_deg))


def main() -> None:
    for a in (0.5, 1.0, 2.0, 4.0):
        d = distance_from_angle(45, a)
        print(f"angle {a:3.1f} deg -> {d / 1852:.2f} nautical miles")


if __name__ == "__main__":
    main()
