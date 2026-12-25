"""JK flip-flop and a 3-bit synchronous counter built from three of them."""


class JK:
    """Edge-triggered JK flip-flop: 00 hold, 01 reset, 10 set, 11 toggle."""

    def __init__(self) -> None:
        self.q = 0

    def clock(self, j: int, k: int) -> int:
        self.q = (j & (1 - self.q)) | ((1 - k) & self.q)
        return self.q


class Counter3:
    """Synchronous up-counter: T inputs are J=K=lower bits ANDed together."""

    def __init__(self) -> None:
        self.ff = [JK(), JK(), JK()]

    def value(self) -> int:
        return sum(f.q << i for i, f in enumerate(self.ff))

    def tick(self) -> int:
        q = [f.q for f in self.ff]
        t = [1, q[0], q[0] & q[1]]
        for f, ti in zip(self.ff, t):
            f.clock(ti, ti)
        return self.value()


if __name__ == "__main__":
    f = JK()
    assert [f.clock(*x) for x in [(1, 0), (0, 0), (1, 1), (1, 1), (0, 1)]] == [1, 1, 0, 1, 0]
    c = Counter3()
    seq = [c.tick() for _ in range(9)]
    print(seq)
    assert seq == [1, 2, 3, 4, 5, 6, 7, 0, 1]
