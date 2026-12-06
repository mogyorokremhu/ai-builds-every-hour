"""Fenwick (binary indexed) tree: the lowest-set-bit trick x & -x drives both walks."""


class Fenwick:
    def __init__(self, n: int) -> None:
        self.n = n
        self.tree = [0] * (n + 1)

    @classmethod
    def from_list(cls, values: list[int]) -> "Fenwick":
        f = cls(len(values))
        for i, v in enumerate(values, 1):
            f.tree[i] += v
            j = i + (i & -i)
            if j <= f.n:
                f.tree[j] += f.tree[i]
        return f

    def add(self, i: int, delta: int) -> None:
        """Add delta at 1-based index i."""
        while i <= self.n:
            self.tree[i] += delta
            i += i & -i

    def prefix(self, i: int) -> int:
        """Sum of the first i elements."""
        s = 0
        while i > 0:
            s += self.tree[i]
            i &= i - 1
        return s

    def range_sum(self, lo: int, hi: int) -> int:
        """Sum of elements lo..hi (1-based, inclusive)."""
        return self.prefix(hi) - self.prefix(lo - 1)


def _self_check() -> None:
    import random
    vals = [random.randint(-50, 50) for _ in range(100)]
    f = Fenwick.from_list(vals)
    for _ in range(200):
        i = random.randint(1, 100)
        d = random.randint(-9, 9)
        vals[i - 1] += d
        f.add(i, d)
        lo = random.randint(1, 100)
        hi = random.randint(lo, 100)
        assert f.range_sum(lo, hi) == sum(vals[lo - 1:hi])


if __name__ == "__main__":
    _self_check()
    f = Fenwick.from_list([3, 1, 4, 1, 5, 9, 2, 6])
    print("prefix sums:", [f.prefix(i) for i in range(1, 9)])
    print("sum[3..6] =", f.range_sum(3, 6))
    print("self-check ok")
