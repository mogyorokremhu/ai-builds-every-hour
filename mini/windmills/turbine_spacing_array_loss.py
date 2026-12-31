"""Array loss estimate: Jensen-style wake deficit for turbines in a row."""
import math


def wake_deficit(distance_d: float, ct: float = 0.8, k: float = 0.05) -> float:
    """Fractional speed deficit at distance_d rotor diameters downstream (Jensen model)."""
    return (1 - math.sqrt(1 - ct)) / (1 + 2 * k * distance_d) ** 2


def row_power_fraction(n: int, spacing_d: float) -> float:
    """Average power fraction of n turbines in a row aligned with the wind (cubic in speed, first-neighbour wake only)."""
    total = 1.0
    for _ in range(1, n):
        total += (1 - wake_deficit(spacing_d)) ** 3
    return total / n


if __name__ == "__main__":
    for s in (3, 5, 7, 10):
        print(f"spacing {s:>2} D: deficit {wake_deficit(s):.3f}, 5-turbine row {row_power_fraction(5, s):.3f}")
    assert wake_deficit(10) < wake_deficit(3)
    assert row_power_fraction(1, 5) == 1.0
    assert row_power_fraction(5, 10) > row_power_fraction(5, 3)
    print("ok")
