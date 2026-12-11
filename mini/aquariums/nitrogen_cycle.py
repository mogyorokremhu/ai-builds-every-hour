"""Toy nitrogen-cycle simulation: ammonia -> nitrite -> nitrate in a new tank."""


def simulate(days: int = 40, ammonia_in: float = 2.0) -> list[tuple[int, float, float, float]]:
    """Return (day, ammonia, nitrite, nitrate) in ppm. Bacteria colonies grow as food appears."""
    nh3 = ammonia_in
    no2 = no3 = 0.0
    bact1 = bact2 = 0.02  # relative colony sizes
    rows = []
    for day in range(1, days + 1):
        eat1 = min(nh3, bact1 * 3)
        nh3 += -eat1
        no2 += eat1
        bact1 = min(1.0, bact1 * (1.25 if eat1 > 0.05 else 1.0))
        eat2 = min(no2, bact2 * 3)
        no2 -= eat2
        no3 += eat2
        bact2 = min(1.0, bact2 * (1.2 if eat2 > 0.05 else 1.0))
        nh3 += 0.3  # fish waste keeps coming
        rows.append((day, nh3, no2, no3))
    return rows


if __name__ == "__main__":
    print("day  NH3   NO2   NO3")
    for d, a, b, c in simulate()[::3]:
        print(f"{d:3d} {a:5.2f} {b:5.2f} {c:6.2f}")
