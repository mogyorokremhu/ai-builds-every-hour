"""Shadow length of a lighthouse tower for several sun elevations."""
import math


def shadow_m(height_m: float, sun_elev_deg: float) -> float:
    """Horizontal shadow length for a given sun elevation."""
    return height_m / math.tan(math.radians(sun_elev_deg))


def main() -> None:
    for e in (10, 20, 30, 45, 60, 80):
        print(f"sun {e:2d} deg -> 35 m tower casts {shadow_m(35, e):7.1f} m")


if __name__ == "__main__":
    main()
