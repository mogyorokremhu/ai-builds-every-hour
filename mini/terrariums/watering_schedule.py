"""Days until a closed terrarium needs water, from lid tightness and light."""


def days_between_watering(lid_tight: float, light_hours: float) -> float:
    """lid_tight in 0..1 (1 = sealed). More light and a looser lid dry it out faster."""
    loss = (1.0 - lid_tight) * 0.9 + 0.02 * light_hours
    return round(max(1.0, 3.0 / max(loss, 0.01)), 1)


if __name__ == "__main__":
    for tight in (1.0, 0.8, 0.5, 0.0):
        print(f"lid {tight:.1f}, 10 h light: water every {days_between_watering(tight, 10)} days")
