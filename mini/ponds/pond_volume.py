"""Pond volume and liner size for rectangular, circular and kidney-shaped ponds."""
import math


def rect_volume_litres(length_m: float, width_m: float, depth_m: float) -> float:
    return length_m * width_m * depth_m * 1000 * 0.85  # 0.85 allows for sloped sides


def circle_volume_litres(diameter_m: float, depth_m: float) -> float:
    return math.pi * (diameter_m / 2) ** 2 * depth_m * 1000 * 0.85


def kidney_volume_litres(length_m: float, width_m: float, depth_m: float) -> float:
    return length_m * width_m * depth_m * 1000 * 0.70


def liner_size(length_m: float, width_m: float, depth_m: float, overlap_m: float = 0.3) -> tuple[float, float]:
    """Liner length and width: pond size + 2 x depth + overlap on each side."""
    return length_m + 2 * depth_m + 2 * overlap_m, width_m + 2 * depth_m + 2 * overlap_m


if __name__ == "__main__":
    print(f"rect 3x2x0.8 m: {rect_volume_litres(3, 2, 0.8):.0f} L")
    print(f"circle 2.5 m x 0.7 m: {circle_volume_litres(2.5, 0.7):.0f} L")
    print(f"kidney 4x2.5x0.9 m: {kidney_volume_litres(4, 2.5, 0.9):.0f} L")
    print("liner for 3x2x0.8: %.1f x %.1f m" % liner_size(3, 2, 0.8))
