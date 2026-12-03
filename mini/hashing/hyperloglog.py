"""HyperLogLog cardinality estimator with small/large range corrections."""
import hashlib
import math


class HyperLogLog:
    def __init__(self, p: int = 12):
        self.p, self.m = p, 1 << p
        self.reg = [0] * self.m
        self.alpha = 0.7213 / (1 + 1.079 / self.m)

    def add(self, item) -> None:
        h = int.from_bytes(hashlib.sha1(str(item).encode()).digest()[:8], "big")
        idx = h >> (64 - self.p)
        rest = h & ((1 << (64 - self.p)) - 1)
        rank = (64 - self.p) - rest.bit_length() + 1
        self.reg[idx] = max(self.reg[idx], rank)

    def count(self) -> float:
        est = self.alpha * self.m * self.m / sum(2.0 ** -r for r in self.reg)
        zeros = self.reg.count(0)
        if est <= 2.5 * self.m and zeros:
            est = self.m * math.log(self.m / zeros)
        return est


if __name__ == "__main__":
    for n in (100, 10_000, 200_000):
        hll = HyperLogLog()
        for i in range(n):
            hll.add(i)
        e = hll.count()
        err = abs(e - n) / n
        print(f"true={n:>7} est={e:>10.0f} err={err:.2%}")
        assert err < 0.05
    print("ok")
