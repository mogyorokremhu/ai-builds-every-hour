"""Toy model: distance of a thrown paper plane vs launch angle.

Climb to the apex on a ballistic arc (horizontal travel vx * t_up), then glide down from the apex height at a
fixed glide ratio. Steeper throws trade horizontal speed for height; real planes stall, so this is only a toy.
"""
from math import sin, cos, radians

G = 9.81


def total_distance(speed: float, angle_deg: float, height: float = 1.5, glide_ratio: float = 6.0) -> float:
    a = radians(angle_deg)
    vx, vy = speed * cos(a), speed * sin(a)
    apex = height + vy * vy / (2 * G)
    return vx * (vy / G) + glide_ratio * apex


def best_angle(speed: float, glide_ratio: float = 6.0) -> int:
    return max(range(0, 91), key=lambda d: total_distance(speed, d, glide_ratio=glide_ratio))


def main() -> None:
    for ang in (0, 15, 30, 45, 60, 75):
        print(f"{ang:>2} deg: {total_distance(8, ang):5.1f} m")
    assert total_distance(8, 0) == 6.0 * 1.5
    assert best_angle(8, glide_ratio=1.0) < best_angle(8, glide_ratio=6.0)  # poor gliders want flatter throws
    assert total_distance(8, 45) > total_distance(8, 0)


if __name__ == "__main__":
    main()
