"""Ballonet air volume needed to keep envelope pressure constant while climbing."""
import math


def pressure_ratio(h: float) -> float:
    """ISA troposphere pressure relative to sea level."""
    return (1 - 0.0065 * h / 288.15) ** 5.2559


def ballonet_air_left(total_volume: float, start_fill: float, h: float) -> float:
    """Air volume (m^3) left in the ballonets at altitude h.

    start_fill is the air fraction at sea level; the gas expands as pressure drops and pushes air out.
    """
    gas0 = total_volume * (1 - start_fill)
    gas_at_h = gas0 / pressure_ratio(h)
    return max(0.0, total_volume - gas_at_h)


def pressure_height(start_fill: float) -> float:
    """Altitude where the ballonets are empty (bisection)."""
    lo, hi = 0.0, 10000.0
    for _ in range(60):
        mid = (lo + hi) / 2
        if (1 - start_fill) / pressure_ratio(mid) >= 1:
            hi = mid
        else:
            lo = mid
    return lo


if __name__ == "__main__":
    print(f"pressure height at 20% air: {pressure_height(0.2):.0f} m")
    print(f"air left at 1000 m: {ballonet_air_left(10000, 0.2, 1000):.0f} m^3")
