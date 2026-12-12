"""Saros eclipse cycle: 223 synodic months (~6585.32 days) from a known eclipse."""
from datetime import datetime, timedelta

SYNODIC = 29.530588853
SAROS_DAYS = 223 * SYNODIC


def next_in_series(start: datetime, count: int = 5) -> list[datetime]:
    """Dates of the following eclipses in the same Saros series."""
    return [start + timedelta(days=SAROS_DAYS * k) for k in range(1, count + 1)]


def main() -> None:
    start = datetime(2017, 8, 21, 18, 26)  # total solar eclipse
    print(f"Saros length: {SAROS_DAYS:.4f} days")
    print(f"Eclipse {start:%Y-%m-%d %H:%M} UTC; same series continues:")
    for d in next_in_series(start):
        print(f"  {d:%Y-%m-%d %H:%M} UTC")


if __name__ == "__main__":
    main()
