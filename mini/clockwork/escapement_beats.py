"""Escapement beat maths: beats per hour, frequency in Hz, and daily drift from a rate error."""


def beats_per_hour(hz: float) -> float:
    """A watch ticking at `hz` full oscillations/s makes 2 beats per oscillation."""
    return hz * 2 * 3600


def daily_drift(actual_bph: float, nominal_bph: float) -> float:
    """Seconds gained (+) or lost (-) per day."""
    return (actual_bph / nominal_bph - 1) * 86400


if __name__ == "__main__":
    for hz in (2.5, 3.0, 4.0):
        print(f"{hz} Hz = {beats_per_hour(hz):,.0f} bph")
    print("28800 nominal, running 28795 ->", round(daily_drift(28795, 28800), 2), "s/day")
