"""Temperature at altitude using the environmental lapse rate."""

STD_LAPSE = 6.5  # K per km (ISA troposphere)
DRY_ADIABATIC = 9.8
MOIST_ADIABATIC = 5.0


def temp_at(t0_c: float, alt_m: float, lapse: float = STD_LAPSE) -> float:
    return t0_c - lapse * alt_m / 1000.0


def stability(env_lapse: float) -> str:
    if env_lapse > DRY_ADIABATIC:
        return "absolutely unstable"
    if env_lapse > MOIST_ADIABATIC:
        return "conditionally unstable"
    return "absolutely stable"


if __name__ == "__main__":
    assert abs(temp_at(15, 1000) - 8.5) < 1e-9
    assert stability(11) == "absolutely unstable"
    assert stability(6.5) == "conditionally unstable"
    assert stability(3) == "absolutely stable"
    for alt in (0, 500, 2000, 5000):
        print(f"{alt:>5} m: {temp_at(15, alt):6.1f} C")
