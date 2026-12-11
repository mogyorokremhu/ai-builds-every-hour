"""Tidal stream rates by the Admiralty rule of twelfths for currents (hours around high water).

Run: python tidal_stream.py [springs_knots] [neaps_knots] [tide_factor 0..1]
"""
import sys

# fraction of max rate for each hour after slack (rule-of-twelfths style: 1,2,3,3,2,1 twelfths of the swing)
HOURLY = [0.25, 0.60, 0.95, 0.95, 0.60, 0.25]


def interpolate_rate(springs: float, neaps: float, factor: float) -> float:
    """Max rate for a day: factor 0 = neaps, 1 = springs."""
    if not 0 <= factor <= 1:
        raise ValueError("factor must be between 0 and 1")
    return neaps + (springs - neaps) * factor


def stream_profile(max_rate: float) -> list[float]:
    """Mean rate (knots) for each of the six hours after slack water."""
    return [round(max_rate * f, 2) for f in HOURLY]


def distance_over_hours(max_rate: float, start_hour: int, hours: int) -> float:
    """Nautical miles of set carried by the stream starting `start_hour` after slack (0-5)."""
    prof = stream_profile(max_rate)
    return round(sum(prof[(start_hour + i) % 6] for i in range(hours)) if start_hour + hours <= 6
                 else sum(prof[min(start_hour + i, 5)] for i in range(hours)), 2)


if __name__ == "__main__":
    a = sys.argv[1:]
    sp, np, fac = (float(a[0]) if a else 3.4), (float(a[1]) if len(a) > 1 else 1.7), (float(a[2]) if len(a) > 2 else 0.5)
    m = interpolate_rate(sp, np, fac)
    print(f"max rate today: {m:.2f} kn")
    for h, r in enumerate(stream_profile(m), 1):
        print(f"hour {h}: {r:>5.2f} kn  " + "#" * round(r * 6))
    print(f"3 hours from slack carries {distance_over_hours(m, 0, 3)} nm")
