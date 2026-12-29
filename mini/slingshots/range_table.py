"""Range and peak height for a range of launch angles (no drag)."""
import math

G = 9.81


def flight(v: float, angle_deg: float) -> tuple[float, float]:
    a = math.radians(angle_deg)
    return v * v * math.sin(2 * a) / G, (v * math.sin(a)) ** 2 / (2 * G)


if __name__ == "__main__":
    print("angle  range  height")
    for ang in range(15, 76, 15):
        r, h = flight(20, ang)
        print(f"{ang:5d} {r:6.1f} {h:7.1f}")
