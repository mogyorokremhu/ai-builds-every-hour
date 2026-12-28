"""Tidal bore: will an incoming tide form a bore, and how fast does it travel?

Rule of thumb: bores need a tidal range above ~6 m at the mouth and a funnel-shaped, shallowing channel.
Speed of a bore front (shallow-water approx): c = sqrt(g * h1) * sqrt((1 + h2/h1) * (1 + ... )/2)
Run: python tide_bore.py [range_m channel_depth_m]
"""
import math
import sys

G = 9.81


def bore_possible(tidal_range: float, channel_depth: float) -> bool:
    """Bore is likely when the range is >= 6 m and the range is large relative to depth."""
    return tidal_range >= 6.0 and tidal_range / channel_depth >= 0.5


def bore_speed(depth_before: float, bore_height: float) -> float:
    """Front speed (m/s) of a hydraulic jump moving into still water of depth h1 with jump height dh."""
    h1, h2 = depth_before, depth_before + bore_height
    return math.sqrt(G * h2 * (h1 + h2) / (2 * h1))


def arrival_time(distance_km: float, speed: float) -> float:
    """Minutes for the bore to travel a stretch of river."""
    return distance_km * 1000 / speed / 60


if __name__ == "__main__":
    a = [float(x) for x in sys.argv[1:]]
    rng, depth = a if len(a) == 2 else (8.0, 3.0)
    print(f"range {rng} m, depth {depth} m -> bore possible: {bore_possible(rng, depth)}")
    h = min(rng * 0.15, depth)
    v = bore_speed(depth, h)
    print(f"bore height {h:.2f} m, speed {v:.2f} m/s ({v * 3.6:.1f} km/h), 20 km in {arrival_time(20, v):.0f} min")
