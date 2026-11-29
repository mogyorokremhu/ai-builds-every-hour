"""Bounding box around a point for a given radius, and a point-in-box test."""
from math import radians, degrees, cos

R_KM = 6371.0088


def bounding_box(lat: float, lon: float, radius_km: float) -> tuple[float, float, float, float]:
    """Return (min_lat, min_lon, max_lat, max_lon) enclosing the circle."""
    dlat = degrees(radius_km / R_KM)
    dlon = degrees(radius_km / (R_KM * cos(radians(lat))))
    return lat - dlat, lon - dlon, lat + dlat, lon + dlon


def in_box(lat: float, lon: float, box) -> bool:
    mn_lat, mn_lon, mx_lat, mx_lon = box
    return mn_lat <= lat <= mx_lat and mn_lon <= lon <= mx_lon


if __name__ == "__main__":
    box = bounding_box(47.4979, 19.0402, 10)
    print("Budapest 10 km box:", tuple(round(v, 4) for v in box))
    print("Szentendre inside?", in_box(47.6694, 19.0753, box))
    print("Centre inside?", in_box(47.4979, 19.0402, box))
