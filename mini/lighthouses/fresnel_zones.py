"""Fresnel lens: ring count and prism angle sketch for a lens of given focal length."""
import math


def ring_radii(focal_m: float, rings: int, pitch_m: float = 0.02):
    """Radii of concentric ring centres, equally spaced."""
    return [round(pitch_m * (i + 0.5), 3) for i in range(rings)]


def ring_tilt_deg(radius_m: float, focal_m: float) -> float:
    """Angle of the refracting facet needed to bend a ray from the focus to horizontal (thin lens)."""
    return math.degrees(math.atan2(radius_m, focal_m)) / 2


def main() -> None:
    f = 0.92
    for r in ring_radii(f, 6):
        print(f"r={r:5.3f} m tilt={ring_tilt_deg(r, f):5.2f} deg")


if __name__ == "__main__":
    main()
