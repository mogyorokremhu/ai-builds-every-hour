"""Check whether a vehicle fits a loading gauge, with curve overhang allowance."""
import math


def overhang(radius_m: float, bogie_centres_m: float, body_length_m: float) -> tuple[float, float]:
    """Return (inner, outer) body offset in metres on a curve (chord approximation)."""
    inner = bogie_centres_m ** 2 / (8 * radius_m)
    outer = (body_length_m ** 2 - bogie_centres_m ** 2) / (8 * radius_m)
    return inner, outer


def fits(width_m: float, gauge_half_width_m: float, radius_m: float,
         bogie_centres_m: float, body_length_m: float) -> bool:
    _, outer = overhang(radius_m, bogie_centres_m, body_length_m)
    return width_m / 2 + outer <= gauge_half_width_m


if __name__ == "__main__":
    for r in (2000, 300, 150):
        i, o = overhang(r, 14.0, 20.0)
        print(f"R={r:>5} m  inner={i*1000:6.0f} mm  outer={o*1000:6.0f} mm  fits={fits(2.9, 1.7, r, 14.0, 20.0)}")
