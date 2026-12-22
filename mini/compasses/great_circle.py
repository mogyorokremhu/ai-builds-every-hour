"""Initial bearing and distance between two points on the globe.

Run: python great_circle.py lat1 lon1 lat2 lon2
Defaults to Budapest -> Reykjavik.
"""
import math
import sys

R_KM = 6371.0


def bearing_distance(lat1, lon1, lat2, lon2):
    p1, p2 = math.radians(lat1), math.radians(lat2)
    dl = math.radians(lon2 - lon1)
    y = math.sin(dl) * math.cos(p2)
    x = math.cos(p1) * math.sin(p2) - math.sin(p1) * math.cos(p2) * math.cos(dl)
    brg = (math.degrees(math.atan2(y, x)) + 360) % 360
    a = (math.sin((p2 - p1) / 2) ** 2
         + math.cos(p1) * math.cos(p2) * math.sin(dl / 2) ** 2)
    return brg, 2 * R_KM * math.asin(math.sqrt(a))


if __name__ == "__main__":
    args = [float(a) for a in sys.argv[1:5]] or [47.5, 19.04, 64.15, -21.94]
    b, d = bearing_distance(*args)
    print(f"initial bearing {b:.1f} deg, distance {d:.0f} km")
