"""Light schedule: ramped sunrise/sunset percentages across the photoperiod."""


def schedule(on_hour: float, hours: float, ramp: float = 1.0, peak: int = 80) -> list[tuple[float, int]]:
    """Return (hour, intensity %) steps every 30 minutes with a linear ramp up and down."""
    steps = []
    t = on_hour - ramp
    end = on_hour + hours + ramp
    while t <= end + 1e-9:
        if t < on_hour:
            level = peak * (t - (on_hour - ramp)) / ramp
        elif t > on_hour + hours:
            level = peak * ((on_hour + hours + ramp) - t) / ramp
        else:
            level = peak
        steps.append((t % 24, round(level)))
        t += 0.5
    return steps


def energy_wh(watts: float, steps: list[tuple[float, int]]) -> float:
    """Energy for one day, treating each 30 minute step as constant at its intensity."""
    return sum(watts * pct / 100 * 0.5 for _, pct in steps)


if __name__ == "__main__":
    s = schedule(10, 7)
    for h, pct in s:
        print(f"{int(h):02d}:{int(h % 1 * 60):02d}  {pct:3d}% " + "#" * (pct // 4))
    print(f"A 30 W lamp uses {energy_wh(30, s):.0f} Wh per day")
