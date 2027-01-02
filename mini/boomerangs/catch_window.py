"""Time window in which a returning boomerang is catchable near the thrower."""


def catch_window(speed_ms: float, catch_radius_m: float = 1.5) -> float:
    """Seconds spent inside the catch radius on the final approach (straight-line pass)."""
    return 2 * catch_radius_m / speed_ms


if __name__ == "__main__":
    for v in (6, 10, 14):
        print(f"arrival {v} m/s -> window {catch_window(v):.2f} s")
