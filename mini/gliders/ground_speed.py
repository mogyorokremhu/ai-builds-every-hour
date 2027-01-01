"""Glider ground speed and effective glide ratio in a headwind or tailwind."""


def ground_speed(airspeed_ms: float, wind_along_ms: float) -> float:
    """Wind along the track: positive is a tailwind, negative a headwind."""
    return airspeed_ms + wind_along_ms


def effective_glide_ratio(airspeed_ms: float, lift_to_drag: float, wind_along_ms: float) -> float:
    """Distance over ground per unit height lost."""
    sink = airspeed_ms / lift_to_drag
    return ground_speed(airspeed_ms, wind_along_ms) / sink


def speed_to_fly_penalty(airspeed_ms: float, lift_to_drag: float, headwind_ms: float) -> float:
    """Fraction of still-air glide distance lost to a headwind."""
    still = effective_glide_ratio(airspeed_ms, lift_to_drag, 0)
    return 1 - effective_glide_ratio(airspeed_ms, lift_to_drag, -headwind_ms) / still


if __name__ == "__main__":
    for w in (-10, 0, 10):
        print(f"wind {w:+d} m/s: glide ratio {effective_glide_ratio(28, 40, w):.1f}")
    print(f"10 m/s headwind loses {speed_to_fly_penalty(28, 40, 10):.0%} of range")
