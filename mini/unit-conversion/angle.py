"""Angle conversions: degrees, radians, gradians, turns, arcminutes, arcseconds, mils."""
import math

PER_TURN = {"deg": 360.0, "rad": 2 * math.pi, "grad": 400.0, "turn": 1.0,
            "arcmin": 21600.0, "arcsec": 1296000.0, "mil": 6400.0}


def convert(value: float, src: str, dst: str) -> float:
    """Convert an angle between units listed in PER_TURN."""
    return value / PER_TURN[src] * PER_TURN[dst]


def dms(deg: float) -> str:
    """Format decimal degrees as D° M' S\"."""
    sign = "-" if deg < 0 else ""
    deg = abs(deg)
    d = int(deg); m = int((deg - d) * 60); s = (deg - d - m / 60) * 3600
    return f"{sign}{d}° {m}' {s:.2f}\""


if __name__ == "__main__":
    print(convert(180, "deg", "rad"), convert(1, "turn", "grad"), dms(40.7128))
