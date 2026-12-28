"""How high can a person climb before a ladder slips? (wall frictionless)"""
import math


def max_safe_fraction(angle_deg: float, mu: float, climber_kg: float = 80, ladder_kg: float = 10) -> float:
    """Fraction of ladder length the climber can ascend before slipping starts."""
    t = math.tan(math.radians(angle_deg))
    # Torque about foot: N_wall*L*sin = W_l*(L/2)*cos + W_c*x*cos, with N_wall = mu*(W_l+W_c)
    # => x/L = (mu*(Wl+Wc)*t - Wl/2) / Wc
    f = (mu * (ladder_kg + climber_kg) * t - ladder_kg / 2) / climber_kg
    return max(0.0, min(1.0, f))


if __name__ == "__main__":
    for mu in (0.3, 0.5, 0.8):
        row = ", ".join(f"{a} deg: {max_safe_fraction(a, mu) * 100:3.0f}%" for a in (60, 70, 75, 80))
        print(f"mu {mu}: {row}")
