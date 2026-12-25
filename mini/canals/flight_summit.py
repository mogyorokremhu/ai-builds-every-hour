"""Plan a flight of locks: gates, lift per lock and total passage time over a hill."""
from __future__ import annotations


def plan(total_rise: float, max_lift: float = 3.0) -> list[float]:
    """Split `total_rise` metres into the fewest equal locks no taller than `max_lift`."""
    n = int(-(-total_rise // max_lift))
    return [total_rise / n] * n


def passage_minutes(locks: int, minutes_per_lock: float = 12.0, walk_between: float = 2.0) -> float:
    """Total time for one boat to climb a flight of `locks` locks."""
    return locks * minutes_per_lock + max(0, locks - 1) * walk_between


def main() -> None:
    rise = 69.0
    flight = plan(rise)
    print(f"Climbing {rise:.0f} m needs {len(flight)} locks of {flight[0]:.2f} m each")
    print(f"Passage time: {passage_minutes(len(flight)) / 60:.1f} hours")


if __name__ == "__main__":
    main()
