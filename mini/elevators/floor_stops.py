"""Expected number of stops an elevator makes: n riders pick random floors among F floors."""
from __future__ import annotations


def expected_stops(riders: int, floors: int) -> float:
    """E[distinct floors chosen] = F * (1 - (1 - 1/F)^n)."""
    return floors * (1 - (1 - 1 / floors) ** riders)


if __name__ == "__main__":
    for n in (1, 4, 8, 16):
        print(f"{n:2d} riders, 20 floors: {expected_stops(n, 20):.2f} stops")
