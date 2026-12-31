"""When to swab the chanter reed: moisture builds linearly and flattens pitch."""


def minutes_until_flat(limit_cents: float = 10.0, cents_per_min: float = 0.8) -> float:
    return limit_cents / cents_per_min


def swab_schedule(set_minutes: float, limit_cents: float = 10.0, cents_per_min: float = 0.8) -> list[float]:
    """Swab times (minutes) so drift never exceeds the limit during a set."""
    step = minutes_until_flat(limit_cents, cents_per_min)
    t, out = step, []
    while t < set_minutes:
        out.append(round(t, 1))
        t += step
    return out


if __name__ == "__main__":
    print("swab at:", swab_schedule(60))
