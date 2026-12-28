"""Drone reed air use: how much bag air a drone reed burns per second at a given pressure."""
import math


def flow_l_per_s(pressure_kpa: float, gap_mm2: float = 0.8, cd: float = 0.6, rho: float = 1.2) -> float:
    """Orifice flow Q = Cd * A * sqrt(2 dP / rho), in litres per second."""
    area = gap_mm2 * 1e-6
    return cd * area * math.sqrt(2 * pressure_kpa * 1000 / rho) * 1000


def bag_runtime_s(bag_litres: float, pressure_kpa: float, drones: int = 3) -> float:
    """Seconds the bag alone could feed the drones with no blowing."""
    return bag_litres / (drones * flow_l_per_s(pressure_kpa))


if __name__ == "__main__":
    for p in (2.5, 3.0, 3.5):
        print(f"{p} kPa: {flow_l_per_s(p):.3f} L/s per drone, bag lasts {bag_runtime_s(4.0, p):.0f} s")
