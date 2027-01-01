"""Great-circle distance and initial course between two positions."""
import math


def distance_nm(lat1: float, lon1: float, lat2: float, lon2: float) -> float:
    """Haversine distance in nautical miles (1 arcminute of arc = 1 nm)."""
    p1, p2 = math.radians(lat1), math.radians(lat2)
    dl = math.radians(lon2 - lon1)
    a = math.sin((p2 - p1) / 2) ** 2 + math.cos(p1) * math.cos(p2) * math.sin(dl / 2) ** 2
    return math.degrees(2 * math.asin(math.sqrt(a))) * 60


def initial_course(lat1: float, lon1: float, lat2: float, lon2: float) -> float:
    """Initial true course in degrees 0-360."""
    p1, p2 = math.radians(lat1), math.radians(lat2)
    dl = math.radians(lon2 - lon1)
    y = math.sin(dl) * math.cos(p2)
    x = math.cos(p1) * math.sin(p2) - math.sin(p1) * math.cos(p2) * math.cos(dl)
    return math.degrees(math.atan2(y, x)) % 360


if __name__ == "__main__":
    # Lisbon to New York
    print(f"{distance_nm(38.72, -9.14, 40.71, -74.0):.0f} nm, course {initial_course(38.72, -9.14, 40.71, -74.0):.0f}")
