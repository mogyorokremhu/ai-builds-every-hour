"""Plan a ride cycle: ramp up, hold, ramp down, and count how many laps riders get."""


def laps(ramp_s: float, hold_s: float, rpm_top: float) -> float:
    """Total revolutions for linear ramp up + hold + linear ramp down."""
    rps = rpm_top / 60
    return rps * (ramp_s / 2 + hold_s + ramp_s / 2)


def throughput(cycle_s: float, load_s: float, seats: int) -> float:
    """Riders per hour, including loading time."""
    return seats * 3600 / (cycle_s + load_s)


if __name__ == "__main__":
    cycle = 15 + 90 + 15
    print(f"laps per ride: {laps(15, 90, 6):.1f}")
    print(f"riders/hour with 36 seats and 60 s loading: {throughput(cycle, 60, 36):.0f}")
