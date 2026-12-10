"""Mercator projection: latitude/longitude to x/y and the scale distortion by latitude."""
import math

def project(lat: float, lon: float, lon0: float = 0.0) -> tuple[float, float]:
    x = math.radians(lon - lon0)
    y = math.log(math.tan(math.pi / 4 + math.radians(lat) / 2))
    return x, y

def scale_factor(lat: float) -> float:
    return 1 / math.cos(math.radians(lat))

if __name__ == "__main__":
    for city, lat, lon in [("Equator", 0, 0), ("Budapest", 47.5, 19.0), ("Oslo", 59.9, 10.7), ("Békéscsaba", 46.7, 21.1)]:
        x, y = project(lat, lon)
        print(f"{city:11s} x={x:6.3f} y={y:6.3f} scale x{scale_factor(lat):.2f}")
