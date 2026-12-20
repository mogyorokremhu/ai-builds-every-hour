"""Name the 32 points of the compass and print an ASCII rose.

Run: python compass_rose.py [degrees]
"""
import sys

POINTS = ["N", "NbE", "NNE", "NEbN", "NE", "NEbE", "ENE", "EbN",
          "E", "EbS", "ESE", "SEbE", "SE", "SEbS", "SSE", "SbE",
          "S", "SbW", "SSW", "SWbS", "SW", "SWbW", "WSW", "WbS",
          "W", "WbN", "WNW", "NWbW", "NW", "NWbN", "NNW", "NbW"]


def point_name(degrees: float) -> str:
    """Nearest of the 32 points (11.25 degrees each)."""
    return POINTS[round((degrees % 360) / 11.25) % 32]


def rose() -> str:
    return "\n".join([
        "        N",
        "     NW | NE",
        "       \\|/",
        "  W ----+---- E",
        "       /|\\",
        "     SW | SE",
        "        S",
    ])


if __name__ == "__main__":
    deg = float(sys.argv[1]) if len(sys.argv) > 1 else 123.0
    print(rose())
    print(f"{deg:.1f} deg is {point_name(deg)}")
