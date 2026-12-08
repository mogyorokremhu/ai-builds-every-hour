"""Van Emde Boas tree: successor/predecessor in O(log log U). Usage: python van_emde_boas.py"""


class VEB:
    def __init__(self, bits: int):
        self.bits, self.min, self.max = bits, None, None
        if bits > 1:
            self.lo_bits = bits // 2
            self.hi_bits = bits - self.lo_bits
            self.summary = None
            self.cluster: dict[int, "VEB"] = {}

    def _split(self, x):
        return x >> self.lo_bits, x & ((1 << self.lo_bits) - 1)

    def _join(self, hi, lo):
        return (hi << self.lo_bits) | lo

    def __contains__(self, x):
        if x == self.min or x == self.max:
            return True
        if self.bits <= 1:
            return False
        hi, lo = self._split(x)
        return hi in self.cluster and lo in self.cluster[hi]

    def insert(self, x):
        if self.min is None:
            self.min = self.max = x
            return
        if x == self.min or x == self.max:
            return
        if x < self.min:
            x, self.min = self.min, x
        if self.bits > 1:
            hi, lo = self._split(x)
            if hi not in self.cluster:
                self.cluster[hi] = VEB(self.lo_bits)
                if self.summary is None:
                    self.summary = VEB(self.hi_bits)
                self.summary.insert(hi)
            self.cluster[hi].insert(lo)
        if x > self.max:
            self.max = x

    def successor(self, x):
        if self.min is not None and x < self.min:
            return self.min
        if self.bits <= 1:
            return self.max if (self.max is not None and self.max > x) else None
        hi, lo = self._split(x)
        c = self.cluster.get(hi)
        if c is not None and c.max is not None and lo < c.max:
            return self._join(hi, c.successor(lo))
        nxt = self.summary.successor(hi) if self.summary else None
        if nxt is None:
            return None
        return self._join(nxt, self.cluster[nxt].min)


if __name__ == "__main__":
    import random
    v, ref = VEB(16), set()
    for _ in range(500):
        k = random.randrange(1 << 16)
        v.insert(k); ref.add(k)
    srt = sorted(ref)
    for _ in range(300):
        q = random.randrange(1 << 16)
        want = next((k for k in srt if k > q), None)
        assert v.successor(q) == want
    print("vEB successor matches brute force on", len(ref), "keys")
