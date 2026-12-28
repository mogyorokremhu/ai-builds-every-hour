"""Lunitidal interval: predict high water from the moon's transit time at a port.

HW time = moon transit + lunitidal interval. Moon transits ~50 minutes later each day.
Run: python lunitidal_interval.py [interval_h days]
"""
import sys

MOON_DELAY_MIN = 50.47


def transit_minutes(day: int, first_transit_min: float = 12 * 60) -> float:
    """Minutes after midnight (not wrapped) of the moon's transit on day N."""
    return first_transit_min + day * MOON_DELAY_MIN


def high_water(day: int, interval_h: float) -> float:
    """High water minutes after midnight (mod 24h) for the day."""
    return (transit_minutes(day) + interval_h * 60) % (24 * 60)


def fmt(m: float) -> str:
    return f"{int(m // 60):02d}:{int(m % 60):02d}"


if __name__ == "__main__":
    a = [float(x) for x in sys.argv[1:]]
    interval, days = (a[0], int(a[1])) if len(a) == 2 else (5.5, 7)
    for d in range(days):
        print(f"day {d}: HW {fmt(high_water(d, interval))}")
