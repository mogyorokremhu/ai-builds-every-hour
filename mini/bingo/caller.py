"""Bingo caller: draws balls without replacement and announces them as B-12 style calls."""
import random


def letter(n: int) -> str:
    return "BINGO"[(n - 1) // 15]


class Caller:
    def __init__(self, rng: random.Random):
        self.pool = list(range(1, 76))
        rng.shuffle(self.pool)
        self.called: list[int] = []

    def draw(self) -> str:
        n = self.pool.pop()
        self.called.append(n)
        return f"{letter(n)}-{n}"


if __name__ == "__main__":
    c = Caller(random.Random(3))
    print(", ".join(c.draw() for _ in range(10)))
    assert len(set(c.called)) == 10 and all(1 <= n <= 75 for n in c.called)
    assert letter(1) == "B" and letter(16) == "I" and letter(75) == "O"
    print("ok")
