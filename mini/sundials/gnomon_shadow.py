"""Shadow length of a vertical gnomon from sun altitude."""
import math


def shadow_length(height: float, altitude_deg: float) -> float:
    """Shadow length for a gnomon of `height` when the sun is `altitude_deg` high."""
    if altitude_deg <= 0:
        return math.inf
    return height / math.tan(math.radians(altitude_deg))


def noon_altitude(lat: float, decl: float) -> float:
    """Solar altitude at local noon (northern/southern aware)."""
    return 90 - abs(lat - decl)


if __name__ == "__main__":
    for decl, name in ((23.44, "June solstice"), (0, "equinox"), (-23.44, "Dec solstice")):
        alt = noon_altitude(47.5, decl)
        print(f"{name:14} noon alt {alt:5.1f}°  1m gnomon shadow {shadow_length(1, alt):5.2f} m")
