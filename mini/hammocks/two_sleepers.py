"""Rope tension when two sleepers share a hammock. Run: python two_sleepers.py."""
import math

G = 9.81


def tension_each_end(total_kg: float, sag_angle_deg: float) -> float:
    """Newtons per anchor for a symmetric hang at the given angle below horizontal."""
    return total_kg * G / (2 * math.sin(math.radians(sag_angle_deg)))


if __name__ == "__main__":
    for kg in (80, 140, 180):
        print(f"{kg} kg @30 deg: {tension_each_end(kg, 30):7.0f} N per end")
