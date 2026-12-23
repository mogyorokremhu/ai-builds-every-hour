"""Plan a competition set: pick tunes in order until the time limit is reached."""


def plan(tunes: list[tuple[str, float]], limit_min: float, gap_min: float = 0.25) -> list[str]:
    """Greedy in-order selection of (name, minutes) tunes fitting `limit_min` including gaps."""
    chosen, used = [], 0.0
    for name, mins in tunes:
        extra = mins + (gap_min if chosen else 0.0)
        if used + extra <= limit_min:
            chosen.append(name)
            used += extra
    return chosen


if __name__ == "__main__":
    tunes = [("March", 3.5), ("Strathspey", 3.0), ("Reel", 2.5), ("Jig", 2.0)]
    print(plan(tunes, 9.0))
