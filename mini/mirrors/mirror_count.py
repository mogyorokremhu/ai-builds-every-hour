"""Number of images formed by two plane mirrors at angle theta: 360/theta - 1 (when 360/theta is an integer).

Usage: python mirror_count.py
"""
from __future__ import annotations


def image_count(theta_deg: float) -> int:
    if theta_deg <= 0 or theta_deg > 180:
        raise ValueError("angle must be in (0, 180]")
    n = 360 / theta_deg
    return int(n) - 1 if n == int(n) else int(n)


if __name__ == "__main__":
    for t in (180, 120, 90, 72, 60, 45, 30, 40, 50):
        print(f"{t:3} deg -> {image_count(t)} images")
