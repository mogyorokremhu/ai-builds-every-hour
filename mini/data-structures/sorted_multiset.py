"""Sorted multiset on a bisect-maintained list: add, remove, count, rank, kth. Usage: python sorted_multiset.py"""
from bisect import bisect_left, bisect_right, insort


class SortedMultiset:
    def __init__(self, items=()):
        self.a = sorted(items)

    def add(self, x): insort(self.a, x)

    def remove(self, x):
        i = bisect_left(self.a, x)
        if i == len(self.a) or self.a[i] != x:
            raise KeyError(x)
        del self.a[i]

    def count(self, x): return bisect_right(self.a, x) - bisect_left(self.a, x)
    def rank(self, x): return bisect_left(self.a, x)      # elements strictly smaller
    def kth(self, k): return self.a[k]
    def __len__(self): return len(self.a)


if __name__ == "__main__":
    s = SortedMultiset([5, 1, 5, 3])
    s.add(5); s.add(2)
    assert s.count(5) == 3 and s.rank(3) == 2 and s.kth(0) == 1 and len(s) == 6
    s.remove(5)
    assert s.count(5) == 2
    try:
        s.remove(99)
        raise SystemExit("should fail")
    except KeyError:
        pass
    print("sorted multiset ok:", s.a)
