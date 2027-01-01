"""Ribbon wear: how print darkness fades as a typewriter ribbon is used and when to advance it."""


def darkness(strikes: int, capacity: int = 20000, floor: float = 0.15) -> float:
    """Print darkness (1.0 fresh .. floor worn) after `strikes` key hits on one ribbon spot, exponential decay."""
    if strikes < 0:
        raise ValueError("strikes must be >= 0")
    return floor + (1 - floor) * 0.5 ** (strikes / (capacity / 4))


def strikes_until(threshold: float, capacity: int = 20000, floor: float = 0.15) -> int:
    """First strike count where darkness drops to `threshold`."""
    n = 0
    while darkness(n, capacity, floor) > threshold:
        n += 250
    return n


if __name__ == "__main__":
    for s in (0, 2000, 5000, 10000, 20000):
        print(f"{s:6d} strikes -> darkness {darkness(s):.2f}")
    print("readable (0.5) after about", strikes_until(0.5), "strikes")
