"""Torricelli's law: outflow speed and drain time of a cylindrical basin."""
import math

G = 9.81


def outflow_speed(head: float) -> float:
    """Speed (m/s) of water leaving a hole `head` metres below the surface."""
    return math.sqrt(2 * G * head)


def drain_time(basin_area: float, hole_area: float, head: float, cd: float = 0.62) -> float:
    """Seconds to empty a basin of cross-section `basin_area` (m^2) through a hole."""
    return basin_area / (cd * hole_area) * math.sqrt(2 * head / G)


if __name__ == "__main__":
    for h in (0.25, 0.5, 1.0, 2.0):
        print(f"head {h:4} m -> {outflow_speed(h):5.2f} m/s")
    t = drain_time(basin_area=3.0, hole_area=0.0005, head=0.8)
    print(f"3 m^2 basin, 5 cm^2 drain, 0.8 m deep: {t / 60:.1f} min")
