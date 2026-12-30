"""Weathervane alignment: a vane with a tail area behind its pivot weathercocks into the wind."""
import math

def restoring_torque(angle_rad: float, wind_ms: float, tail_area_m2: float, arm_m: float, rho: float = 1.2) -> float:
    """Torque (N*m) turning the vane toward the wind when it is yawed by angle_rad."""
    return 0.5 * rho * wind_ms ** 2 * tail_area_m2 * arm_m * math.sin(angle_rad)

def settle(angle0: float, wind_ms: float, inertia: float = 0.02, damping: float = 0.05,
           tail_area: float = 0.04, arm: float = 0.3, dt: float = 0.005, t_max: float = 20.0) -> float:
    """Simulate the vane and return the time (s) until it stays within 1 degree of the wind."""
    a, w, t, quiet = angle0, 0.0, 0.0, 0.0
    while t < t_max:
        w += (-restoring_torque(a, wind_ms, tail_area, arm) - damping * w) / inertia * dt
        a += w * dt
        t += dt
        quiet = quiet + dt if abs(a) < math.radians(1) and abs(w) < 0.05 else 0.0
        if quiet > 0.5:
            return t - 0.5
    return math.inf

if __name__ == "__main__":
    print(f"settles in {settle(math.radians(120), 6.0):.2f} s from 120 degrees at 6 m/s")
