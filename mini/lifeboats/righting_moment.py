"""Righting arm GZ of a simple boat: GZ = GM * sin(heel) * cos(heel), vanishing at 90 degrees."""
import math

def righting_arm(gm_m: float, heel_deg: float) -> float:
    """GZ (m) for a heel angle; zero at and beyond 90 degrees."""
    h = math.radians(heel_deg)
    return gm_m * math.sin(h) * math.cos(h) if heel_deg < 90 else 0.0

def capsize_angle(gm_m: float, step_deg: float = 0.5) -> float:
    """First heel angle (deg) at which GZ is no longer positive; 90 for this model."""
    a = step_deg
    while a < 90 and righting_arm(gm_m, a) > 0:
        a += step_deg
    return a

def righting_moment(displacement_kg: float, gm_m: float, heel_deg: float) -> float:
    """Moment in N*m."""
    return displacement_kg * 9.81 * righting_arm(gm_m, heel_deg)

if __name__ == "__main__":
    for h in (10, 30, 45, 60, 80):
        print(f"{h:2d} deg: GZ={righting_arm(0.8, h):.3f} m  M={righting_moment(4000, 0.8, h):.0f} N*m")
    print("capsize angle:", capsize_angle(0.8))
