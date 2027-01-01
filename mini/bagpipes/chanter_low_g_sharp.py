"""Low-G pitch shift versus blowing pressure: blowing harder sharpens the chanter."""


def pitch_shift_cents(pressure_pa: float, ref_pa: float = 3000.0, cents_per_kpa: float = 12.0) -> float:
    """Cents sharp (+) or flat (-) of the reference pitch at the given bag pressure."""
    return (pressure_pa - ref_pa) / 1000.0 * cents_per_kpa


def pressure_for_shift(target_cents: float, ref_pa: float = 3000.0, cents_per_kpa: float = 12.0) -> float:
    """Bag pressure (Pa) that gives the requested shift in cents."""
    return ref_pa + target_cents / cents_per_kpa * 1000.0


if __name__ == "__main__":
    for p in (2500, 3000, 3500, 4000):
        print(f"{p} Pa: {pitch_shift_cents(p):+.1f} cents")
    print(f"+5 cents needs {pressure_for_shift(5):.0f} Pa")
