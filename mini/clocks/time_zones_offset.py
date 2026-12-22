"""Convert a clock time between fixed UTC offsets.
Usage: python time_zones_offset.py 14:30 +1 -5   (14:30 at UTC+1 -> UTC-5)"""
import sys


def convert(hhmm: str, src: float, dst: float) -> str:
    h, m = map(int, hhmm.split(":"))
    total = (h * 60 + m - round(src * 60) + round(dst * 60)) % 1440
    day = ""
    raw = h * 60 + m - round(src * 60) + round(dst * 60)
    if raw < 0:
        day = " (previous day)"
    elif raw >= 1440:
        day = " (next day)"
    return f"{total // 60:02d}:{total % 60:02d}{day}"


if __name__ == "__main__":
    t, s, d = sys.argv[1:4] if len(sys.argv) >= 4 else ("14:30", "+1", "-5")
    print(convert(t, float(s), float(d)))
