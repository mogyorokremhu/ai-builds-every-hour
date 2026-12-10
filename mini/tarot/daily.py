"""Card of the day: the same date always gives the same card. Usage: python daily.py [YYYY-MM-DD] [name]"""
import datetime
import sys

from deck import draw


def card_of_day(day: datetime.date, name: str = "") -> tuple[str, bool]:
    """Deterministic single card for a date (and optional person's name)."""
    return draw(f"{day.isoformat()}:{name}", 1)[0]


def week(start: datetime.date, name: str = "") -> list[tuple[datetime.date, str, bool]]:
    return [(start + datetime.timedelta(days=i),) + card_of_day(start + datetime.timedelta(days=i), name) for i in range(7)]


if __name__ == "__main__":
    day = datetime.date.fromisoformat(sys.argv[1]) if len(sys.argv) > 1 else datetime.date.today()
    who = sys.argv[2] if len(sys.argv) > 2 else ""
    for d, card, rev in week(day, who):
        print(f"{d:%a %Y-%m-%d}  {card}{' (reversed)' if rev else ''}")
