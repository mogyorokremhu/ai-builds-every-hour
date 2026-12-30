"""Search area for a drifting lifeboat: drift = current + leeway (a % of wind speed)."""
import math

def drift_vector(current_kn, current_to_deg, wind_kn, wind_to_deg, leeway=0.03):
    """Drift speed (knots) as (east, north) components."""
    def comp(speed, deg):
        r = math.radians(deg)
        return speed * math.sin(r), speed * math.cos(r)
    ce, cn = comp(current_kn, current_to_deg)
    we, wn = comp(wind_kn * leeway, wind_to_deg)
    return ce + we, cn + wn

def search_radius_nm(hours: float, drift_error_kn: float = 0.4, position_error_nm: float = 2.0) -> float:
    """Radius of uncertainty: initial position error plus error that grows with time."""
    return position_error_nm + drift_error_kn * hours

def search_area_nm2(hours: float) -> float:
    return math.pi * search_radius_nm(hours) ** 2

if __name__ == "__main__":
    e, n = drift_vector(1.0, 90, 25, 180)
    print(f"drift: {e:.2f} kn east, {n:.2f} kn north")
    for h in (1, 6, 12, 24):
        print(f"{h:2d} h -> {search_area_nm2(h):7.0f} nm^2")
