"""Kite line ceiling: height reached for a given line length and elevation angle."""
import math


def height(line_m: float, angle_deg: float, sag: float = 0.1) -> float:
    """Height above hand (m) with `sag` fraction of line lost to catenary sag."""
    return line_m * (1 - sag) * math.sin(math.radians(angle_deg))


if __name__ == "__main__":
    for line in (50, 100, 200):
        row = "  ".join(f"{a}deg:{height(line, a):6.1f}m" for a in (30, 45, 60))
        print(f"line {line:3d} m -> {row}")
