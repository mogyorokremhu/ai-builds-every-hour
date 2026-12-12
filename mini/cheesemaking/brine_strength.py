"""Brine planner: salt needed for a target salinity and the Baume reading."""

def salt_for_brine(water_kg: float, target_pct: float) -> float:
    """Salt (kg) so that salt/(salt+water) == target_pct/100."""
    if not 0 < target_pct < 27:
        raise ValueError("target must be within (0, 27) percent (saturation ~26.4%)")
    f = target_pct / 100
    return water_kg * f / (1 - f)


def baume(target_pct: float) -> float:
    """Rough degrees Baume for a salt brine (approx. 0.79 per % w/w up to ~25%)."""
    return target_pct * 0.79


if __name__ == "__main__":
    for pct in (18, 20, 23):
        print(f"{pct}% brine: {salt_for_brine(4, pct):.3f} kg salt per 4 kg water, ~{baume(pct):.1f} Be")
    assert abs(salt_for_brine(4, 20) - 1.0) < 1e-9
    print("ok")
