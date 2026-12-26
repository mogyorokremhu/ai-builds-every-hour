"""Nakaya diagram: which snow crystal habit grows at a given temperature and humidity.

Usage: python snow_crystal_habit.py [temp_C] [supersaturation_pct]
"""
import sys

BANDS = [(0, -4, "thin plates", "needles"), (-4, -10, "needles / columns", "hollow columns"),
         (-10, -22, "plates and sectored plates", "sectored plates"),
         (-22, -40, "columns and thick plates", "bullet rosettes")]


def habit(temp_c: float, supersat_pct: float) -> str:
    if temp_c > 0:
        return "liquid water"
    for hi, lo, low, high in BANDS:
        if lo <= temp_c <= hi:
            if temp_c <= -12 and temp_c >= -17 and supersat_pct >= 10:
                return "stellar dendrites"
            return high if supersat_pct >= 15 else low
    return "bullet rosettes"


if __name__ == "__main__":
    t = float(sys.argv[1]) if len(sys.argv) > 1 else -15.0
    s = float(sys.argv[2]) if len(sys.argv) > 2 else 12.0
    print(f"{t} C, {s}% supersaturation -> {habit(t, s)}")
    for tt in range(-2, -32, -4):
        print(f"{tt:4d} C: " + " | ".join(f"{ss:2d}%: {habit(tt, ss)}" for ss in (2, 12, 25)))
