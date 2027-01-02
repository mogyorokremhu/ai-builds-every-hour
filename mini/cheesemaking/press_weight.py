"""Pressing schedule: kg of weight per stage from cheese mass and a pressure ramp."""

RAMP = ((0.5, 0.25), (1.0, 0.5), (1.5, 1.0))  # (hours, kg per kg of cheese)


def schedule(cheese_kg: float) -> list[tuple[float, float]]:
    """Return [(hours, total kg weight)] stages."""
    if cheese_kg <= 0:
        raise ValueError("cheese mass must be positive")
    return [(h, round(cheese_kg * k, 3)) for h, k in RAMP]


if __name__ == "__main__":
    for h, w in schedule(2.0):
        print(f"{h:>4} h at {w} kg")
    assert schedule(2.0)[-1] == (1.5, 2.0)
    print("ok")
