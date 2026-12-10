"""Sourdough starter feeding planner.

Usage: python sourdough_feed.py [starter_g] [ratio]   (ratio like 1:5:5)
"""
import sys


def feed(starter_g: float, ratio: str = "1:5:5") -> dict:
    """Return flour/water to add so starter:flour:water follows ``ratio``."""
    s, f, w = (float(x) for x in ratio.split(":"))
    unit = starter_g / s
    return {"keep_g": starter_g, "flour_g": unit * f, "water_g": unit * w,
            "total_g": starter_g + unit * (f + w)}


def peak_hours(temp_c: float, ratio: str = "1:5:5") -> float:
    """Rough hours to peak: halves for each +8 C around 24 C, longer for big feeds."""
    s, f, w = (float(x) for x in ratio.split(":"))
    base = 4.0 + 1.2 * ((f + w) / (2 * s) - 1)
    return round(base * 2 ** ((24 - temp_c) / 8), 1)


if __name__ == "__main__":
    g = float(sys.argv[1]) if len(sys.argv) > 1 else 20
    r = sys.argv[2] if len(sys.argv) > 2 else "1:5:5"
    print(feed(g, r))
    for t in (18, 24, 28):
        print(f"at {t} C peak in ~{peak_hours(t, r)} h")
