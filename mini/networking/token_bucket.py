"""Token-bucket traffic shaper with an injectable clock; reports allowed vs dropped packets.

Usage: python token_bucket.py   (demo + self-check)
"""


class TokenBucket:
    def __init__(self, rate: float, burst: float, now: float = 0.0):
        self.rate, self.burst = rate, burst
        self.tokens, self.last = burst, now

    def allow(self, now: float, cost: float = 1.0) -> bool:
        self.tokens = min(self.burst, self.tokens + (now - self.last) * self.rate)
        self.last = now
        if self.tokens >= cost:
            self.tokens -= cost
            return True
        return False


def simulate(arrivals: list[float], rate: float, burst: float) -> tuple[int, int]:
    tb = TokenBucket(rate, burst, arrivals[0])
    ok = sum(tb.allow(t) for t in arrivals)
    return ok, len(arrivals) - ok


if __name__ == "__main__":
    # 10 packets at once: only the burst passes
    assert simulate([0.0] * 10, rate=1, burst=3) == (3, 7)
    # steady 2 pkt/s against rate 1: about half pass after the burst
    ok, dropped = simulate([i * 0.5 for i in range(20)], rate=1, burst=1)
    assert 9 <= ok <= 11, ok
    tb = TokenBucket(5, 5); [tb.allow(0) for _ in range(5)]
    assert not tb.allow(0) and tb.allow(0.2)
    print("token bucket: ok")
