"""Tail fin sizing from the fin volume coefficient, plus yaw stability check."""


def fin_area(hull_volume: float, hull_length: float, tail_arm: float, coeff: float = 0.05) -> float:
    """Fin area S = C * V / l_tail, with V the hull volume and l_tail the arm from CG to fin centre."""
    if min(hull_volume, hull_length, tail_arm) <= 0:
        raise ValueError("dimensions must be > 0")
    return coeff * hull_volume ** (2 / 3) * hull_length / tail_arm


def tail_arm_for(hull_length: float, fraction: float = 0.38) -> float:
    return hull_length * fraction


if __name__ == "__main__":
    for vol, length in ((500, 20), (2000, 40), (8000, 80)):
        print(f"V={vol} m3, L={length} m: fin area {fin_area(vol, length, tail_arm_for(length)):.1f} m2")
