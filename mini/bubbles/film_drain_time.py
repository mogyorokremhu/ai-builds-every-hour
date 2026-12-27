"""Rough time for a vertical soap film to thin by gravity drainage: thickness h(t) ~ sqrt(3*mu*H/(2*rho*g*t))."""
import math

def thickness(t_s: float, height_m: float = 0.05, mu: float = 0.003, rho: float = 1000.0, g: float = 9.81) -> float:
    """Film thickness (m) near the top after t seconds (rigid-interface model)."""
    return math.sqrt(3 * mu * height_m / (2 * rho * g * t_s))

def time_to_thickness(h_m: float, **kw) -> float:
    """Inverse: seconds until the film has thinned to h_m."""
    height = kw.get("height_m", 0.05); mu = kw.get("mu", 0.003); rho = kw.get("rho", 1000.0); g = kw.get("g", 9.81)
    return 3 * mu * height / (2 * rho * g * h_m ** 2)

if __name__ == "__main__":
    for t in (1, 10, 60, 600):
        print(f"t={t:4d}s  h={thickness(t) * 1e9:8.1f} nm")
    t = time_to_thickness(thickness(30))
    assert abs(t - 30) < 1e-6
    print("ok")
