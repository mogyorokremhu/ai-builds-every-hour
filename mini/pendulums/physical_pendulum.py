"""Physical (compound) pendulum: period of a rod swinging about a pivot, and the best pivot."""
import math

G = 9.81


def rod_period(length: float, pivot: float) -> float:
    """Small-angle period of a uniform rod of ``length`` pivoted ``pivot`` metres from its centre."""
    i_over_m = length ** 2 / 12 + pivot ** 2
    return 2 * math.pi * math.sqrt(i_over_m / (G * pivot))


def fastest_pivot(length: float) -> float:
    """Pivot distance from the centre that minimises the period: L / sqrt(12)."""
    return length / math.sqrt(12)


if __name__ == "__main__":
    L = 1.0
    for d in (0.1, 0.2, fastest_pivot(L), 0.4, 0.5):
        print(f"pivot {d:.3f} m -> T = {rod_period(L, d):.4f} s")
