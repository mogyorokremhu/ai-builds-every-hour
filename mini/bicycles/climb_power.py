"""Power needed to climb: gravity + rolling + air drag, and the resulting climbing speed."""

def power_watts(speed_kmh, grade, mass_kg=80, crr=0.005, cda=0.35, rho=1.2):
    """Steady-state watts at the pedals (ignores drivetrain loss)."""
    v = speed_kmh / 3.6
    gravity = mass_kg * 9.81 * grade * v
    rolling = mass_kg * 9.81 * crr * v
    drag = 0.5 * rho * cda * v ** 3
    return gravity + rolling + drag

def climb_speed(watts, grade, **kw):
    """Speed (km/h) sustainable at ``watts``, by bisection."""
    lo, hi = 0.1, 80.0
    for _ in range(60):
        mid = (lo + hi) / 2
        lo, hi = (mid, hi) if power_watts(mid, grade, **kw) < watts else (lo, mid)
    return lo

if __name__ == "__main__":
    for g in (0.0, 0.04, 0.08, 0.12):
        print(f"{g:4.0%} grade: 250 W -> {climb_speed(250, g):4.1f} km/h, "
              f"W/kg(80kg) {250 / 80:.2f}")
