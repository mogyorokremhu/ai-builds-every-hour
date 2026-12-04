"""Vending machine as a finite state machine (coins in cents)."""
PRICE = 75
COINS = {"n": 5, "d": 10, "q": 25}


class Vending:
    def __init__(self, price: int = PRICE) -> None:
        self.price = price
        self.credit = 0
        self.log: list[str] = []

    def insert(self, coin: str) -> None:
        self.credit += COINS[coin]
        self.log.append(f"insert {coin}: credit={self.credit}")

    def push(self) -> str:
        if self.credit < self.price:
            self.log.append(f"push: need {self.price - self.credit} more")
            return "need more"
        change = self.credit - self.price
        self.credit = 0
        self.log.append(f"push: dispensed, change={change}")
        return f"dispensed, change {change}"


if __name__ == "__main__":
    v = Vending()
    for c in "qqdq":
        v.insert(c)
        print(v.push())
    print("\n".join(v.log))
