"""Plumb-and-level check: how far out of level may a ladder foot sit before it is unsafe?"""
import math


def tilt_from_shim(shim_mm: float, foot_spacing_mm: float) -> float:
    """Sideways tilt (degrees) when one foot is raised by `shim_mm`."""
    return math.degrees(math.atan2(shim_mm, foot_spacing_mm))


def shim_limit(foot_spacing_mm: float, max_tilt_deg: float = 1.5) -> float:
    """Largest shim (mm) that keeps tilt within `max_tilt_deg`."""
    return foot_spacing_mm * math.tan(math.radians(max_tilt_deg))


if __name__ == "__main__":
    for spacing in (400, 500, 600):
        print(f"feet {spacing} mm apart: max shim {shim_limit(spacing):.1f} mm; "
              f"20 mm shim tilts {tilt_from_shim(20, spacing):.2f} deg")
