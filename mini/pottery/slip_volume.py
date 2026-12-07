"""Slip casting: slip needed for a mold and casting-time estimate."""


def slip_needed(mold_cc: float, slip_density: float = 1.7, waste: float = 0.1) -> float:
    """Kilograms of slip to fill a mold of `mold_cc` cm^3 plus waste fraction."""
    return mold_cc * slip_density / 1000 * (1 + waste)


def cast_minutes(wall_mm: float, k: float = 6.0) -> float:
    """Wall thickness grows roughly with sqrt(time): t = (wall/k)^2 (minutes)."""
    return (wall_mm / k) ** 2 * 10


if __name__ == "__main__":
    print(f"slip for 2000 cc mold: {slip_needed(2000):.2f} kg")
    print(f"4 mm wall: {cast_minutes(4):.1f} min")
