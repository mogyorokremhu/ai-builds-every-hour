"""Set of integers stored as disjoint intervals with add/remove ranges. Usage: python disjoint_interval_set.py"""
from bisect import bisect_left


class IntervalSet:
    def __init__(self):
        self.iv: list[list[int]] = []  # sorted [lo, hi] inclusive

    def add(self, lo, hi):
        i = bisect_left(self.iv, [lo - 1, lo - 1])
        if i > 0 and self.iv[i - 1][1] >= lo - 1:
            i -= 1
        j = i
        while j < len(self.iv) and self.iv[j][0] <= hi + 1:
            lo, hi = min(lo, self.iv[j][0]), max(hi, self.iv[j][1])
            j += 1
        self.iv[i:j] = [[lo, hi]]

    def remove(self, lo, hi):
        out = []
        for a, b in self.iv:
            if b < lo or a > hi:
                out.append([a, b]); continue
            if a < lo: out.append([a, lo - 1])
            if b > hi: out.append([hi + 1, b])
        self.iv = out

    def __contains__(self, x):
        i = bisect_left(self.iv, [x + 1]) - 1
        return i >= 0 and self.iv[i][0] <= x <= self.iv[i][1]

    def __len__(self):
        return sum(b - a + 1 for a, b in self.iv)


if __name__ == "__main__":
    import random
    s, ref = IntervalSet(), set()
    for _ in range(300):
        a = random.randrange(100); b = a + random.randrange(8)
        if random.random() < 0.6:
            s.add(a, b); ref |= set(range(a, b + 1))
        else:
            s.remove(a, b); ref -= set(range(a, b + 1))
    assert len(s) == len(ref) and all((x in s) == (x in ref) for x in range(110))
    print("interval set ok:", s.iv[:5], "...")
