"""Pairing heap: simple mergeable priority queue with O(1) insert/merge. Usage: python pairing_heap.py"""


class PairingHeap:
    def __init__(self):
        self.root = None  # (key, [children])
        self.size = 0

    @staticmethod
    def _meld(a, b):
        if a is None: return b
        if b is None: return a
        if b[0] < a[0]: a, b = b, a
        a[1].append(b)
        return a

    def push(self, key):
        self.root = self._meld(self.root, (key, []))
        self.size += 1

    def peek(self):
        return self.root[0]

    def pop(self):
        key, kids = self.root
        paired = [self._meld(kids[i], kids[i + 1] if i + 1 < len(kids) else None) for i in range(0, len(kids), 2)]
        r = None
        for t in reversed(paired):
            r = self._meld(t, r)
        self.root, self.size = r, self.size - 1
        return key

    def merge(self, other):
        self.root = self._meld(self.root, other.root)
        self.size += other.size
        other.root, other.size = None, 0


if __name__ == "__main__":
    import random
    a, b = PairingHeap(), PairingHeap()
    xs = [random.randint(0, 999) for _ in range(200)]
    for i, x in enumerate(xs):
        (a if i % 2 else b).push(x)
    a.merge(b)
    out = [a.pop() for _ in range(a.size)]
    assert out == sorted(xs)
    print("pairing heap sorted", len(out), "items")
