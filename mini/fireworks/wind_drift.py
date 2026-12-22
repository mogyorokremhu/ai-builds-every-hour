"""Wind drift of a burst's falling stars: how far a glowing ember is carried sideways."""


def drift(fall_height: float, fall_speed: float, wind: float) -> float:
    """Sideways metres for an ember falling `fall_height` m at `fall_speed` m/s in a steady wind (m/s)."""
    if fall_speed <= 0:
        raise ValueError("fall_speed must be positive")
    return wind * fall_height / fall_speed


def lean_angle(fall_speed: float, wind: float) -> float:
    """Degrees from vertical the ember's path leans."""
    import math
    return math.degrees(math.atan2(wind, fall_speed))


if __name__ == "__main__":
    for w in (0, 3, 6, 10):
        print(f"wind {w:2d} m/s: drift {drift(120, 5, w):6.1f} m, lean {lean_angle(5, w):4.1f} deg")
