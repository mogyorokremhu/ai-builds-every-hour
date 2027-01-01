"""Aerodynamic lift of a hull at angle of attack and the speed where it offsets static heaviness."""
import math


def speed_to_offset(heavy_kg: float, volume_m3: float, cl_per_rad: float, alpha_deg: float, rho: float = 1.225) -> float:
    """Airspeed (m/s) at which hull lift (volume^(2/3) reference area) equals `heavy_kg` of weight."""
    cl = cl_per_rad * math.radians(alpha_deg)
    if cl <= 0:
        raise ValueError("need positive lift coefficient")
    area = volume_m3 ** (2 / 3)
    return math.sqrt(2 * heavy_kg * 9.80665 / (rho * area * cl))


if __name__ == "__main__":
    v = speed_to_offset(300, 5000, 1.2, 5)
    print(f"300 kg heavy flies off at {v:.1f} m/s")
    assert 10 < v < 40
