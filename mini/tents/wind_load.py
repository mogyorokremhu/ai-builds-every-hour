"""Wind force on a tent wall: F = 0.5 * rho * Cd * A * v^2."""

def wind_force(area_m2: float, wind_ms: float, cd: float = 1.2, rho: float = 1.225) -> float:
    """Force in newtons on a flat wall of the given area."""
    return 0.5 * rho * cd * area_m2 * wind_ms ** 2

def peg_pull_each(total_n: float, pegs: int) -> float:
    return total_n / pegs

if __name__ == "__main__":
    for v in (5, 10, 15, 20):
        f = wind_force(3.0, v)
        print(f"{v} m/s: {f:.0f} N total, {peg_pull_each(f, 6):.0f} N per peg (6 pegs)")
