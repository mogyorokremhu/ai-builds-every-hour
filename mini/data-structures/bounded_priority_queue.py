"""Keep only the k best items seen so far using a size-k heap. Usage: python bounded_priority_queue.py"""
import heapq
import random


class TopK:
    """Retains the k largest values; push is O(log k)."""

    def __init__(self, k):
        self.k, self.h = k, []

    def push(self, x):
        if len(self.h) < self.k:
            heapq.heappush(self.h, x)
        elif x > self.h[0]:
            heapq.heapreplace(self.h, x)

    def items(self): return sorted(self.h, reverse=True)


if __name__ == "__main__":
    rng = random.Random(7)
    data = [rng.randint(0, 10_000) for _ in range(2000)]
    t = TopK(5)
    for x in data:
        t.push(x)
    assert t.items() == sorted(data, reverse=True)[:5]
    print("top 5:", t.items())
