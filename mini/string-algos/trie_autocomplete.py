"""Trie with prefix counts and top-k autocomplete by weight."""
import heapq


class Trie:
    def __init__(self) -> None:
        self.kids: dict[str, "Trie"] = {}
        self.weight = 0
        self.count = 0

    def insert(self, word: str, weight: int = 1) -> None:
        node = self
        for ch in word:
            node.count += 1
            node = node.kids.setdefault(ch, Trie())
        node.count += 1
        node.weight = weight

    def _find(self, prefix: str):
        node = self
        for ch in prefix:
            node = node.kids.get(ch)
            if node is None:
                return None
        return node

    def with_prefix(self, prefix: str) -> int:
        node = self._find(prefix)
        return 0 if node is None else node.count

    def top(self, prefix: str, k: int = 3) -> list[str]:
        node = self._find(prefix)
        if node is None:
            return []
        found: list[tuple[int, str]] = []
        stack = [(node, prefix)]
        while stack:
            n, w = stack.pop()
            if n.weight:
                found.append((n.weight, w))
            for ch, c in n.kids.items():
                stack.append((c, w + ch))
        return [w for _, w in heapq.nsmallest(k, found, key=lambda t: (-t[0], t[1]))]


if __name__ == "__main__":
    t = Trie()
    for w, x in [("car", 5), ("card", 9), ("care", 2), ("cat", 7), ("dog", 1)]:
        t.insert(w, x)
    assert t.with_prefix("car") == 3 and t.with_prefix("x") == 0
    assert t.top("ca", 2) == ["card", "cat"]
    print(t.top("car"))
