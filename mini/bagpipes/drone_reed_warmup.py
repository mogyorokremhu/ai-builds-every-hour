"""Drone reed warm-up: pitch rises as the reed warms from cold to playing temperature."""


def warmup_pitch(minutes: float, cold_hz: float = 224.0, warm_hz: float = 227.5, tau_min: float = 3.0) -> float:
    """Drone pitch (Hz) `minutes` after first blowing; exponential approach to the warm pitch."""
    import math
    return warm_hz - (warm_hz - cold_hz) * math.exp(-minutes / tau_min)


def minutes_to_within(cents: float, cold_hz: float = 224.0, warm_hz: float = 227.5, tau_min: float = 3.0) -> float:
    """Minutes until the pitch is within `cents` of the warm pitch."""
    import math
    full = 1200 * math.log2(warm_hz / cold_hz)
    return 0.0 if full <= cents else tau_min * math.log(full / cents)


if __name__ == "__main__":
    for m in (0, 1, 3, 6, 10):
        print(f"{m:2d} min: {warmup_pitch(m):.2f} Hz")
    print(f"within 2 cents after {minutes_to_within(2):.1f} min")
