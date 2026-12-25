"""Rough 'scent throw' room-size estimate from wax weight and fragrance load.

Usage: python scent_throw.py [wax_g load_percent]
"""
import sys


def room_area_m2(wax_g: float, load_percent: float) -> float:
    """Heuristic: each gram of fragrance oil scents about 0.12 m2 of room."""
    return wax_g * load_percent / 100 * 0.12


def label(area: float) -> str:
    return "small room" if area < 6 else "medium room" if area < 14 else "large room"


if __name__ == "__main__":
    w, p = (float(sys.argv[1]), float(sys.argv[2])) if len(sys.argv) > 2 else (200.0, 8.0)
    a = room_area_m2(w, p)
    print(f"{w:.0f} g wax at {p}% -> about {a:.1f} m2 ({label(a)})")
