"""Slant guidelines: horizontal offset over a line height for a given pen angle."""
import math


def offset(line_height_mm: float, slant_deg: float) -> float:
    """How far the top of a stroke sits right of its foot."""
    return line_height_mm * math.tan(math.radians(slant_deg))


def guide_marks(width_mm: float, spacing_mm: float, line_height_mm: float, slant_deg: float):
    """Return (x_bottom, x_top) pairs for slanted guide lines across a page."""
    d = offset(line_height_mm, slant_deg)
    n = int(width_mm // spacing_mm) + 1
    return [(i * spacing_mm, i * spacing_mm + d) for i in range(n)]


if __name__ == "__main__":
    for deg in (0, 5, 10, 15):
        print(f"{deg:2d} deg over 22 mm line -> {offset(22, deg):.2f} mm")
    for b, t in guide_marks(30, 10, 22, 5):
        print(f"line from {b:5.1f} to {t:5.1f}")
