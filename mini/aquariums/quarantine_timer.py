"""Quarantine schedule for new fish: days in the tank and a treatment calendar."""
from datetime import date, timedelta


def schedule(start: date, days: int = 28, treat_every: int = 7) -> list[tuple[date, str]]:
    """Return (date, action) pairs: observe daily, treat every `treat_every` days, release on the last day."""
    plan = []
    for d in range(days + 1):
        day = start + timedelta(days=d)
        if d == days:
            action = "release if no symptoms"
        elif d and d % treat_every == 0:
            action = "treatment dose + 30% water change"
        else:
            action = "observe"
        plan.append((day, action))
    return plan


if __name__ == "__main__":
    for day, action in schedule(date(2026, 12, 20), 14):
        print(day.isoformat(), action)
