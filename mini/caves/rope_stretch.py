"""Rope stretch on a cave pitch: dynamic vs static rope under a caver's weight.

Run: python rope_stretch.py
"""


def stretch_m(length_m: float, load_kg: float, stretch_pct_per_100kg: float) -> float:
    """Elongation of a hanging rope, assuming stretch scales linearly with load (rough field rule)."""
    return length_m * stretch_pct_per_100kg / 100 * (load_kg / 100)


def bounce_clearance(pitch_m: float, rope_m: float, load_kg: float, pct: float, floor_gap_m: float) -> float:
    """Margin left above the floor after stretch (negative = you touch down)."""
    return floor_gap_m - stretch_m(rope_m, load_kg, pct)


if __name__ == "__main__":
    for name, pct in (("static (3%)", 3.0), ("semi-static (5%)", 5.0), ("dynamic (30%)", 30.0)):
        s = stretch_m(60, 90, pct)
        print(f"{name:18s} 60 m rope, 90 kg: +{s:5.2f} m, clearance over a 2 m gap: {bounce_clearance(60, 60, 90, pct, 2.0):+.2f} m")
