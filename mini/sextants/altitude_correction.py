"""Correct a sextant altitude (Hs) to observed altitude (Ho) for the Sun's lower limb."""
import math


def dip_arcmin(eye_height_m: float) -> float:
    """Dip of the horizon in arcminutes for an eye height in metres."""
    return 1.76 * math.sqrt(eye_height_m)


def refraction_arcmin(apparent_alt_deg: float) -> float:
    """Mean atmospheric refraction in arcminutes (Bennett's formula)."""
    a = apparent_alt_deg
    return 1 / math.tan(math.radians(a + 7.31 / (a + 4.4)))


def observed_altitude(hs_deg: float, index_error_arcmin: float, eye_height_m: float,
                      semi_diameter_arcmin: float = 16.0) -> float:
    """Return Ho in degrees for a Sun lower-limb sight."""
    ha = hs_deg + index_error_arcmin / 60 - dip_arcmin(eye_height_m) / 60
    ha += (semi_diameter_arcmin - refraction_arcmin(ha)) / 60
    return ha


if __name__ == "__main__":
    print(f"dip at 3 m: {dip_arcmin(3):.2f}'")
    print(f"refraction at 30 deg: {refraction_arcmin(30):.2f}'")
    print(f"Ho for Hs 45.000, IE +1.5', eye 3 m: {observed_altitude(45.0, 1.5, 3):.4f} deg")
