"""Sump buffer: how much water the display overflows into the sump when the pump stops."""


def drain_down_liters(tank_area_cm2: float, water_drop_cm: float) -> float:
    """Litres that leave the display when the level falls to the overflow lip."""
    return tank_area_cm2 * water_drop_cm / 1000


def sump_headroom(sump_capacity_l: float, sump_running_l: float, drain_l: float) -> float:
    """Free litres left in the sump after a power cut (negative means it overflows)."""
    return sump_capacity_l - sump_running_l - drain_l


def max_safe_running_level(sump_capacity_l: float, drain_l: float, margin: float = 0.1) -> float:
    """Highest running volume that still leaves a safety margin of the capacity."""
    return sump_capacity_l * (1 - margin) - drain_l


if __name__ == "__main__":
    d = drain_down_liters(120 * 50, 1.5)
    print(f"drain-down {d:.1f} L, headroom {sump_headroom(60, 40, d):.1f} L")
    print(f"max running level {max_safe_running_level(60, d):.1f} L")
