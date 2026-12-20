"""Staged stocking: add fish in batches, waiting for the cycle to absorb each bioload step."""


def plan(total_fish: int, batch_fraction: float = 0.25, wait_days: int = 14) -> list[tuple[int, int]]:
    """Return (day, fish_to_add) so no batch exceeds batch_fraction of the final stock."""
    batch = max(1, round(total_fish * batch_fraction))
    day, left, out = 0, total_fish, []
    while left > 0:
        n = min(batch, left)
        out.append((day, n))
        left -= n
        day += wait_days
    return out


if __name__ == "__main__":
    for day, n in plan(10):
        print(f"day {day:>3}: add {n}")
