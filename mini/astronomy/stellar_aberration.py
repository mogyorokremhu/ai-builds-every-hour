"""Annual stellar aberration: apparent shift of a star caused by Earth's orbital speed."""
import math

C = 299_792.458          # km/s
EARTH_V = 29.78          # km/s mean orbital speed


def aberration_constant_arcsec(v: float = EARTH_V) -> float:
    """Maximum shift (~20.5") for a star at 90 degrees to the motion."""
    return math.degrees(v / C) * 3600


def shift_arcsec(angle_to_motion_deg: float, v: float = EARTH_V) -> float:
    """Shift for a star at the given angle from Earth's velocity direction."""
    return aberration_constant_arcsec(v) * math.sin(math.radians(angle_to_motion_deg))


if __name__ == "__main__":
    k = aberration_constant_arcsec()
    assert 20.4 < k < 20.7
    assert abs(shift_arcsec(0)) < 1e-9
    assert abs(shift_arcsec(90) - k) < 1e-9
    print(f"aberration constant = {k:.3f} arcsec")
    for a in (0, 30, 60, 90):
        print(f"{a:3d} deg -> {shift_arcsec(a):6.3f} arcsec")
