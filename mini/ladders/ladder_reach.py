"""How high does a ladder reach at a given angle, and how far does its foot sit from the wall?"""
import math


def reach(length_m: float, angle_deg: float) -> tuple[float, float]:
    """Return (height on wall, foot distance from wall) for a ladder of the given length."""
    a = math.radians(angle_deg)
    return length_m * math.sin(a), length_m * math.cos(a)


def length_for_height(height_m: float, angle_deg: float) -> float:
    """Ladder length needed to touch a wall at height_m."""
    return height_m / math.sin(math.radians(angle_deg))


if __name__ == "__main__":
    for ang in (60, 70, 75, 80):
        h, d = reach(5.0, ang)
        print(f"5 m ladder at {ang} deg: reaches {h:.2f} m, foot {d:.2f} m out")
    print(f"To reach 4 m at 75 deg you need {length_for_height(4, 75):.2f} m")
