"""Days to fill a reservoir from its inflow, minus a constant release and evaporation loss."""


def days_to_fill(capacity_m3: float, inflow_m3s: float, release_m3s: float = 0.0, evap_m3s: float = 0.0) -> float:
    """Return days to fill, or raise if the net inflow is not positive."""
    net = inflow_m3s - release_m3s - evap_m3s
    if net <= 0:
        raise ValueError("net inflow is not positive; the reservoir never fills")
    return capacity_m3 / net / 86400


if __name__ == "__main__":
    cap = 250e6  # 250 million m^3
    for inflow in (30, 60, 120):
        print(f"inflow {inflow:>3} m^3/s, release 10: {days_to_fill(cap, inflow, 10, 2):6.1f} days")
