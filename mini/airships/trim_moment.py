"""Trim: how far a ballast mass must move along the hull to level a nose-heavy airship."""


def trim_shift(nose_heavy_kgm: float, ballast_kg: float) -> float:
    """Distance (m) to move ballast toward the tail to cancel a nose-heavy moment (kg*m)."""
    if ballast_kg <= 0:
        raise ValueError("ballast must be positive")
    return nose_heavy_kgm / ballast_kg


def moment(mass_kg: float, arm_m: float) -> float:
    """Moment (kg*m) of a mass at an arm from the centre of buoyancy."""
    return mass_kg * arm_m


if __name__ == "__main__":
    m = moment(800, 12)
    for b in (200, 400, 800):
        print(f"ballast {b} kg: shift {trim_shift(m, b):.1f} m")
