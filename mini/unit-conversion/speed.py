"""Speed converter using metres per second as the base unit."""

UNITS = {"m/s": 1.0, "km/h": 1 / 3.6, "mph": 0.44704, "kn": 1852 / 3600, "ft/s": 0.3048, "mach": 340.29}


def convert(value: float, src: str, dst: str) -> float:
    return value * UNITS[src] / UNITS[dst]


def pace_min_per_km(kmh: float) -> str:
    """Running pace as m:ss per km."""
    secs = round(3600 / kmh)
    return f"{secs // 60}:{secs % 60:02d}/km"


if __name__ == "__main__":
    print(f"100 km/h = {convert(100, 'km/h', 'mph'):.2f} mph")
    print(f"30 kn = {convert(30, 'kn', 'km/h'):.1f} km/h")
    print("12 km/h pace:", pace_min_per_km(12))
