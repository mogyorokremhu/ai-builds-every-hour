"""Guy-line geometry: peg distance and line length for a given pole height and line angle."""
import math

def peg_distance(pole_height: float, angle_deg: float = 45.0) -> float:
    """Horizontal distance from pole base to peg when the line makes angle_deg with the ground."""
    return pole_height / math.tan(math.radians(angle_deg))

def line_length(pole_height: float, angle_deg: float = 45.0) -> float:
    return pole_height / math.sin(math.radians(angle_deg))

if __name__ == "__main__":
    for ang in (30, 45, 60):
        print(f"{ang} deg: peg {peg_distance(1.8, ang):.2f} m, line {line_length(1.8, ang):.2f} m")
