"""A tiny Bloom filter stored in a single Python int."""
import hashlib


class Bloom:
    def __init__(self, nbits: int = 256, nhashes: int = 3) -> None:
        self.nbits, self.nhashes, self.bits = nbits, nhashes, 0

    def _positions(self, item: str):
        for i in range(self.nhashes):
            h = hashlib.sha256(f"{i}:{item}".encode()).digest()
            yield int.from_bytes(h[:8], "big") % self.nbits

    def add(self, item: str) -> None:
        for p in self._positions(item):
            self.bits |= 1 << p

    def __contains__(self, item: str) -> bool:
        return all(self.bits >> p & 1 for p in self._positions(item))

    def fill_ratio(self) -> float:
        return bin(self.bits).count("1") / self.nbits


if __name__ == "__main__":
    b = Bloom(512, 4)
    words = ["apple", "banana", "cherry", "date", "elderberry"]
    for w in words:
        b.add(w)
    assert all(w in b for w in words)  # no false negatives, ever
    fp = sum(f"nope{i}" in b for i in range(1000))
    print(f"fill ratio {b.fill_ratio():.3f}, false positives {fp}/1000")
    print("ok")
