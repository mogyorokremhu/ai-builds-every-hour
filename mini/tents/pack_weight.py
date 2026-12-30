"""Per-person carried weight when a tent is split between hikers."""


def split(components: dict, hikers: int) -> list:
    """Greedy heaviest-first split of component weights (g); returns totals per hiker."""
    totals = [0] * hikers
    for w in sorted(components.values(), reverse=True):
        totals[totals.index(min(totals))] += w
    return totals


if __name__ == "__main__":
    tent = {"inner": 900, "fly": 700, "poles": 600, "pegs": 150, "footprint": 250}
    for n in (1, 2, 3):
        print(n, split(tent, n))
