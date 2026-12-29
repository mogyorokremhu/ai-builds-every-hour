"""Turn a bearing in degrees into a 16-point compass name, and print an ASCII compass rose."""
import sys

POINTS = ["N", "NNE", "NE", "ENE", "E", "ESE", "SE", "SSE",
          "S", "SSW", "SW", "WSW", "W", "WNW", "NW", "NNW"]

def point(bearing: float) -> str:
    return POINTS[int(((bearing % 360) + 11.25) // 22.5) % 16]

def back_bearing(bearing: float) -> float:
    return (bearing + 180) % 360

def rose() -> str:
    return "\n".join([
        "      N",
        "  NW  |  NE",
        "    \\ | /",
        "W ----+---- E",
        "    / | \\",
        "  SW  |  SE",
        "      S",
    ])

if __name__ == "__main__":
    b = float(sys.argv[1]) if len(sys.argv) > 1 else 123.0
    print(f"{b:g}° -> {point(b)}; back bearing {back_bearing(b):g}° ({point(back_bearing(b))})")
    print(rose())
