"""A tiny vending-machine state machine: idle -> has_credit -> dispense."""
from __future__ import annotations

PRICES = {"A1": 125, "A2": 90, "B1": 150, "B2": 65}


class Vending:
    def __init__(self, stock: dict[str, int] | None = None):
        self.stock = dict(stock or {k: 3 for k in PRICES})
        self.credit = 0
        self.log: list[str] = []

    def insert(self, cents: int) -> None:
        if cents not in (5, 10, 25, 100):
            raise ValueError(f"coin {cents} rejected")
        self.credit += cents

    def select(self, slot: str) -> str:
        if slot not in PRICES:
            return "no such slot"
        if self.stock[slot] == 0:
            return "sold out"
        if self.credit < PRICES[slot]:
            return f"need {PRICES[slot] - self.credit} more"
        self.stock[slot] -= 1
        change, self.credit = self.credit - PRICES[slot], 0
        return f"dispensed {slot}, change {change}"

    def refund(self) -> int:
        out, self.credit = self.credit, 0
        return out


if __name__ == "__main__":
    v = Vending()
    for c in (100, 25, 25):
        v.insert(c)
    print(v.select("A1"))
    print(v.select("A2"))
    v.insert(100)
    print(v.select("A2"), v.refund())
