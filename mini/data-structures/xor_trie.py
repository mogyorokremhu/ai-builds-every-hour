"""Binary trie over integers: maximum XOR pair and best XOR partner queries."""
from __future__ import annotations

BITS = 32


class XorTrie:
    def __init__(self, bits: int = BITS) -> None:
        self.bits = bits
        self.root: list = [None, None]

    def insert(self, x: int) -> None:
        node = self.root
        for i in range(self.bits - 1, -1, -1):
            b = (x >> i) & 1
            if node[b] is None:
                node[b] = [None, None]
            node = node[b]

    def best_partner(self, x: int) -> int:
        """Return the stored value maximising x ^ value."""
        node, out = self.root, 0
        for i in range(self.bits - 1, -1, -1):
            b = (x >> i) & 1
            want = 1 - b
            if node[want] is not None:
                out |= want << i
                node = node[want]
            else:
                out |= b << i
                node = node[b]
        return out


def max_xor_pair(nums: list[int]) -> int:
    t = XorTrie()
    best = 0
    for n in nums:
        if t.root[0] is not None or t.root[1] is not None:
            best = max(best, n ^ t.best_partner(n))
        t.insert(n)
    return best


if __name__ == "__main__":
    import random
    nums = [3, 10, 5, 25, 2, 8]
    assert max_xor_pair(nums) == 28
    for _ in range(200):
        a = [random.randrange(1 << 16) for _ in range(random.randint(2, 30))]
        brute = max(x ^ y for i, x in enumerate(a) for y in a[i + 1:])
        assert max_xor_pair(a) == brute
    print("max xor of", nums, "=", max_xor_pair(nums), "- ok")
