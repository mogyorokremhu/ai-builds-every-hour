"""Rudder yaw authority of an airship: side force on a fin and the resulting yaw moment and turn rate."""
import math


def fin_side_force(rho: float, speed: float, area: float, deflection_deg: float, cl_slope: float = 3.0) -> float:
    """Side force (N) of a low-aspect-ratio fin: 0.5*rho*V^2*S*CLalpha*delta."""
    return 0.5 * rho * speed * speed * area * cl_slope * math.radians(deflection_deg)


def yaw_moment(force_n: float, arm_m: float) -> float:
    """Yaw moment (N m) of a side force acting `arm_m` behind the centre."""
    return force_n * arm_m


def initial_yaw_accel(moment_nm: float, yaw_inertia: float) -> float:
    """Initial yaw acceleration (rad/s^2)."""
    if yaw_inertia <= 0:
        raise ValueError("inertia must be positive")
    return moment_nm / yaw_inertia


if __name__ == "__main__":
    for v in (10, 20, 30):
        f = fin_side_force(1.2, v, 25.0, 20)
        m = yaw_moment(f, 40.0)
        print(f"{v:2d} m/s: side force {f:8.0f} N, moment {m:9.0f} N m, yaw accel {initial_yaw_accel(m, 4.0e6):.4f} rad/s^2")
