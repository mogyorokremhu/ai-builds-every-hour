"""Ramp metering: release on-ramp cars at a rate that keeps the freeway just under capacity.

Usage: python ramp_metering.py
"""


def meter_rate(mainline_vph: float, capacity_vph: float = 4200, max_rate: float = 900) -> float:
    """Allowed ramp release (veh/h): spare capacity, clamped to [240, max_rate]."""
    return max(240.0, min(max_rate, capacity_vph - mainline_vph))


def main() -> None:
    print("mainline veh/h | ramp release veh/h | cycle s/vehicle")
    for q in (2800, 3400, 3800, 4000, 4150):
        r = meter_rate(q)
        print(f"{q:14d} | {r:18.0f} | {3600 / r:6.1f}")


if __name__ == "__main__":
    main()
