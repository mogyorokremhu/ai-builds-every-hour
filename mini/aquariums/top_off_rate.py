"""Auto top-off (ATO) reservoir planning: how long a fresh-water tub lasts."""
from __future__ import annotations


def reservoir_days(reservoir_litres: float, evap_litres_per_day: float, reserve_fraction: float = 0.1) -> float:
    """Days until the reservoir hits the reserve level."""
    if evap_litres_per_day <= 0:
        raise ValueError("evaporation must be positive")
    usable = reservoir_litres * (1 - reserve_fraction)
    return usable / evap_litres_per_day


def pump_runtime_s(evap_litres_per_day: float, pump_ml_per_min: float) -> float:
    """Total seconds per day the ATO pump must run."""
    return evap_litres_per_day * 1000 / pump_ml_per_min * 60


def salinity_drift_if_failed(tank_litres: float, evap_litres_per_day: float, days: float, ppt: float = 35.0) -> float:
    """Salinity after `days` of evaporation with no top-off."""
    return ppt * tank_litres / (tank_litres - evap_litres_per_day * days)


if __name__ == "__main__":
    print(f"20 L tub, 1.5 L/day: {reservoir_days(20, 1.5):.1f} days")
    print(f"pump runs {pump_runtime_s(1.5, 100):.0f} s/day")
    print(f"ATO fails 3 days on 200 L: {salinity_drift_if_failed(200, 1.5, 3):.2f} ppt")
