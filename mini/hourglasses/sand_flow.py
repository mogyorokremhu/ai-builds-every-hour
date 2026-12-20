"""Sand flow through an hourglass neck (Beverloo-style): flow rate is independent of the sand height."""
import math


def flow_rate_g_per_s(neck_mm: float, grain_mm: float = 0.2, density: float = 1.5) -> float:
    """Beverloo law: W = 0.58 * rho * sqrt(g) * (D - k*d)^2.5 with k=1.4; rho in g/cm^3."""
    d = (neck_mm - 1.4 * grain_mm) / 10  # cm
    if d <= 0:
        return 0.0
    return 0.58 * density * math.sqrt(981) * d ** 2.5


def run_time_s(sand_g: float, neck_mm: float) -> float:
    w = flow_rate_g_per_s(neck_mm)
    return sand_g / w if w else float("inf")


if __name__ == "__main__":
    for neck in (1.5, 2, 3, 4):
        print(f"neck {neck} mm: {flow_rate_g_per_s(neck):.3f} g/s, 30 g lasts {run_time_s(30, neck) / 60:.1f} min")
