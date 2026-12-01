"""Gate-level SR latch built from two cross-coupled NOR gates, simulated to a fixed point."""


def nor(a: int, b: int) -> int:
    return int(not (a or b))


class SRLatch:
    def __init__(self) -> None:
        self.q, self.qn = 0, 1

    def step(self, s: int, r: int) -> tuple[int, int]:
        for _ in range(4):  # iterate until the feedback loop settles
            q, qn = nor(r, self.qn), nor(s, self.q)
            if (q, qn) == (self.q, self.qn):
                break
            self.q, self.qn = q, qn
        return self.q, self.qn


if __name__ == "__main__":
    latch = SRLatch()
    assert latch.step(1, 0) == (1, 0)  # set
    assert latch.step(0, 0) == (1, 0)  # hold
    assert latch.step(0, 1) == (0, 1)  # reset
    assert latch.step(0, 0) == (0, 1)  # hold
    assert latch.step(1, 1) == (0, 0)  # forbidden state
    print("ok")
