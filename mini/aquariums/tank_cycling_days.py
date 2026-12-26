"""Estimate fishless-cycle length from temperature and seeding, with a daily readiness table."""


def cycle_days(temp_c: float, seeded: bool = False, base_days: float = 35.0) -> float:
    """Nitrifying bacteria roughly double their pace per +5 C between 18 and 30 C; seeding halves the wait."""
    t = min(max(temp_c, 18.0), 30.0)
    days = base_days / (2 ** ((t - 18.0) / 5.0)) * 1.0 + 7.0
    return round(days * (0.5 if seeded else 1.0), 1)


def milestones(total: float) -> dict[str, float]:
    """Typical milestones as fractions of the whole cycle."""
    return {"ammonia drops": round(total * 0.35, 1), "nitrite peak": round(total * 0.6, 1), "ready": total}


if __name__ == "__main__":
    for temp in (20, 25, 28):
        for seeded in (False, True):
            d = cycle_days(temp, seeded)
            print(f"{temp} C seeded={seeded!s:5} -> {d} days {milestones(d)}")
