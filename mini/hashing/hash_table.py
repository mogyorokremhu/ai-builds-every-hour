"""Open-addressing (linear probing) hash table with tombstones and resizing."""

_EMPTY, _DEL = object(), object()


class HashTable:
    def __init__(self, cap: int = 8):
        self.slots = [_EMPTY] * cap
        self.used = 0  # live + tombstones

    def _find(self, key):
        n = len(self.slots)
        i = hash(key) % n
        first_del = None
        for _ in range(n):
            s = self.slots[i]
            if s is _EMPTY:
                return (first_del if first_del is not None else i), False
            if s is _DEL:
                if first_del is None:
                    first_del = i
            elif s[0] == key:
                return i, True
            i = (i + 1) % n
        return first_del, False

    def put(self, key, value):
        if (self.used + 1) * 10 > len(self.slots) * 7:
            self._resize()
        i, found = self._find(key)
        if not found and self.slots[i] is _EMPTY:
            self.used += 1
        self.slots[i] = (key, value)

    def get(self, key, default=None):
        i, found = self._find(key)
        return self.slots[i][1] if found else default

    def remove(self, key) -> bool:
        i, found = self._find(key)
        if found:
            self.slots[i] = _DEL
        return found

    def _resize(self):
        old = [s for s in self.slots if s is not _EMPTY and s is not _DEL]
        self.slots = [_EMPTY] * (len(self.slots) * 2)
        self.used = 0
        for k, v in old:
            self.put(k, v)


if __name__ == "__main__":
    t = HashTable()
    for i in range(100):
        t.put(f"k{i}", i)
    assert all(t.get(f"k{i}") == i for i in range(100))
    assert t.remove("k5") and t.get("k5") is None and not t.remove("k5")
    t.put("k5", 55)
    assert t.get("k5") == 55
    print("ok, capacity", len(t.slots))
