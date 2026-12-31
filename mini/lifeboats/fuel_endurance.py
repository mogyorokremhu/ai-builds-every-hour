"""How long a lifeboat engine can run, and how far it can go, on its fuel."""

def endurance_hours(fuel_l: float, burn_l_per_h: float) -> float:
    """Running time at a steady burn rate."""
    if fuel_l < 0 or burn_l_per_h <= 0:
        raise ValueError("fuel must be >= 0 and burn rate > 0")
    return fuel_l / burn_l_per_h

def range_nm(fuel_l: float, burn_l_per_h: float, speed_kn: float, current_kn: float = 0.0) -> float:
    """Nautical miles made good; a head current (negative) can cancel the range entirely."""
    return endurance_hours(fuel_l, burn_l_per_h) * max(speed_kn + current_kn, 0.0)

def burn_at_speed(base_burn: float, base_speed: float, speed: float) -> float:
    """Resistance grows roughly with speed cubed, so burn scales ~ (v/v0)^3."""
    if base_speed <= 0 or speed < 0:
        raise ValueError("bad speed")
    return base_burn * (speed / base_speed) ** 3

if __name__ == "__main__":
    fuel = 60.0
    for v in (4, 6, 6.0 + 0):
        b = burn_at_speed(8.0, 6.0, v)
        print(f"{v} kn: burn {b:.1f} L/h, range {range_nm(fuel, b, v):.0f} nm")
