"""Morning lobby rush: everyone starts at floor 0. Compare 'ride one at a time' vs full-car trips."""


def trip_time(dests: list[int]) -> int:
    """Ticks for one car to serve all destinations going up, then return to lobby."""
    return 2 * max(dests) + len(dests)  # up + back + 1 tick of door time per stop


def total_time(dests: list[int], capacity: int) -> int:
    """Sort destinations, load cars in groups of `capacity`, run them back to back."""
    ordered = sorted(dests)
    return sum(trip_time(ordered[i:i + capacity]) for i in range(0, len(ordered), capacity))


if __name__ == "__main__":
    floors = [3, 7, 2, 9, 5, 5, 11, 4, 8, 6, 10, 1]
    for cap in (1, 2, 4, 6, 12):
        print(f"capacity {cap:2d}: {total_time(floors, cap):4d} ticks to clear the lobby")
