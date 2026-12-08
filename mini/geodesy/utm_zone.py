"""UTM zone number and latitude band for a lat/lon, including Norway/Svalbard exceptions."""

BANDS = "CDEFGHJKLMNPQRSTUVWXX"


def utm_zone(lat: float, lon: float) -> str:
    """Return e.g. '32U'. Raises ValueError outside 80S..84N."""
    if not -80 <= lat <= 84:
        raise ValueError("UTM covers 80S to 84N only")
    lon = (lon + 180) % 360 - 180
    band = BANDS[min(int((lat + 80) // 8), len(BANDS) - 1)]
    zone = int((lon + 180) // 6) + 1
    if band == "V" and 3 <= lon < 12:
        zone = 32
    if band == "X" and 0 <= lon < 42:
        zone = 31 if lon < 9 else 33 if lon < 21 else 35 if lon < 33 else 37
    return f"{zone}{band}"


def central_meridian(zone: int) -> int:
    return zone * 6 - 183


if __name__ == "__main__":
    for name, la, lo in [("Budapest", 47.5, 19.04), ("Bergen", 60.4, 5.3), ("Longyearbyen", 78.2, 15.6), ("Sydney", -33.9, 151.2)]:
        z = utm_zone(la, lo)
        print(f"{name:13} {z:4} central meridian {central_meridian(int(z[:-1]))}")
