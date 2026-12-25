"""Plan a restock route: refill slots in order of lowest stock relative to demand."""
from __future__ import annotations


def plan(stock: dict[str, int], daily_sales: dict[str, float], capacity: int = 10) -> list[tuple[str, int]]:
    """Return [(slot, units_to_add)] sorted by days-of-stock remaining (most urgent first)."""
    def days_left(s: str) -> float:
        d = daily_sales.get(s, 0.0)
        return float("inf") if d == 0 else stock[s] / d

    order = sorted(stock, key=days_left)
    return [(s, capacity - stock[s]) for s in order if stock[s] < capacity]


if __name__ == "__main__":
    for slot, n in plan({"A1": 2, "A2": 9, "B1": 0, "B2": 5}, {"A1": 3, "A2": 1, "B1": 2, "B2": 0.5}):
        print(f"{slot}: add {n}")
