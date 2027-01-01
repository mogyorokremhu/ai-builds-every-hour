"""How far below the aim line a pebble falls over a given flat-shot distance."""


def drop(distance: float, speed: float, g: float = 9.81) -> float:
    t = distance / speed
    return 0.5 * g * t * t


def aim_offset_angle(distance: float, speed: float) -> float:
    """Approximate upward angle (rad) needed to cancel the drop."""
    return drop(distance, speed) / distance


if __name__ == "__main__":
    assert drop(0, 30) == 0
    assert drop(20, 30) > drop(10, 30)
    for d in (5, 10, 20, 30):
        print(f"{d:2d} m at 30 m/s: drop {drop(d, 30):.2f} m, lift {aim_offset_angle(d, 30):.3f} rad")
