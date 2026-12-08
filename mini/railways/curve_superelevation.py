"""Railway curve cant (superelevation): equilibrium cant, cant deficiency and max speed."""
import math

G = 9.81


def equilibrium_cant_mm(speed_kmh: float, radius_m: float, gauge_mm: float = 1500.0) -> float:
    """Cant (mm) at which lateral acceleration is zero for a given speed."""
    v = speed_kmh / 3.6
    return gauge_mm * v * v / (G * radius_m)


def max_speed_kmh(radius_m: float, cant_mm: float, deficiency_mm: float = 100.0, gauge_mm: float = 1500.0) -> float:
    """Highest speed allowed with the given applied cant plus permitted cant deficiency."""
    v = math.sqrt(G * radius_m * (cant_mm + deficiency_mm) / gauge_mm)
    return v * 3.6


if __name__ == "__main__":
    for r in (300, 600, 1200, 2500):
        print(f"R={r:5d} m: equilibrium cant at 120 km/h = {equilibrium_cant_mm(120, r):6.1f} mm, "
              f"max speed with 120 mm cant = {max_speed_kmh(r, 120):5.1f} km/h")
