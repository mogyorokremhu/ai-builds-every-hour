"""Cuckoo hash set: two tables, two hashes, worst-case O(1) lookup, rehash on cycles."""
from __future__ import annotations

import random

_EMPTY = object()


class CuckooSet:
    def __init__(self, capacity: int = 8, max_kicks: int = 32) -> None:
        self.cap = capacity
        self.max_kicks = max_kicks
        self.size = 0
        self._reset(capacity)

    def _reset(self, cap: int) -> None:
        self.cap = cap
        self.t = [[_EMPTY] * cap, [_EMPTY] * cap]
        self.seeds = (random.getrandbits(32), random.getrandbits(32))

    def _h(self, which: int, key) -> int:
        return hash((self.seeds[which], key)) % self.cap

    def __contains__(self, key) -> bool:
        return self.t[0][self._h(0, key)] == key or self.t[1][self._h(1, key)] == key

    def add(self, key) -> bool:
        if key in self:
            return False
        items = [key]
        while items:
            k = items.pop()
            left = self._place(k)
            if left is not _EMPTY:
                old = [x for tab in self.t for x in tab if x is not _EMPTY]
                self._reset(self.cap * 2)
                items.append(left)
                items.extend(old)
                self.size = 0
                continue
            self.size += 1
        return True

    def _place(self, key):
        """Insert key; return _EMPTY on success or the homeless evicted key."""
        which = 0
        for _ in range(self.max_kicks):
            i = self._h(which, key)
            key, self.t[which][i] = self.t[which][i], key
            if key is _EMPTY:
                return key
            which ^= 1
        return key

    def __len__(self) -> int:
        return self.size


if __name__ == "__main__":
    s = CuckooSet()
    for n in range(500):
        s.add(n * 7)
    assert len(s) == 500
    assert all(n * 7 in s for n in range(500))
    assert 3 not in s and not s.add(7)
    print("cuckoo ok: size", len(s), "capacity", s.cap)
