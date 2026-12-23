"""Length of the shadow a cloud casts on the ground for a given sun elevation."""
import math
import sys


def shadow_offset_km(base_m: float, sun_elevation_deg: float) -> float:
    """Horizontal distance (km) between a cloud and its shadow."""
    if not 0 < sun_elevation_deg <= 90:
        raise ValueError("sun must be above the horizon")
    return base_m / math.tan(math.radians(sun_elevation_deg)) / 1000.0


def shadow_diameter_m(cloud_width_m: float, sun_elevation_deg: float) -> float:
    """Shadow footprint along the sun direction: stretched by 1/sin(elevation)."""
    return cloud_width_m / math.sin(math.radians(sun_elevation_deg))


if __name__ == "__main__":
    b = float(sys.argv[1]) if len(sys.argv) > 1 else 1500.0
    e = float(sys.argv[2]) if len(sys.argv) > 2 else 35.0
    print(f"Shadow lies {shadow_offset_km(b, e):.2f} km from the cloud; 800 m cloud -> "
          f"{shadow_diameter_m(800, e):.0f} m shadow")
