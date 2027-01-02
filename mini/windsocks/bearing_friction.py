"""Wind speed needed to turn a sock's swivel against bearing friction."""


def breakaway_speed(torque_nm: float, arm_m: float, drag_coeff: float, area_m2: float) -> float:
    """Wind speed (m/s) where drag torque equals friction torque."""
    rho = 1.225
    force = torque_nm / arm_m
    return (2 * force / (rho * drag_coeff * area_m2)) ** 0.5


if __name__ == "__main__":
    print(f"{breakaway_speed(0.05, 0.4, 0.8, 0.15):.2f} m/s")
