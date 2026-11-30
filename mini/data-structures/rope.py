"""Rope: balanced-ish string tree with O(log n) index, split and concat."""
from __future__ import annotations


class Rope:
    def __init__(self, text: str = "", left: "Rope | None" = None, right: "Rope | None" = None) -> None:
        self.left, self.right, self.text = left, right, text
        self.weight = len(text) if left is None else left.length()

    def length(self) -> int:
        if self.left is None:
            return len(self.text)
        return self.weight + (self.right.length() if self.right else 0)

    def __len__(self) -> int:
        return self.length()

    def __getitem__(self, i: int) -> str:
        if not 0 <= i < len(self):
            raise IndexError(i)
        if self.left is None:
            return self.text[i]
        if i < self.weight:
            return self.left[i]
        return self.right[i - self.weight]  # type: ignore[index]

    def __add__(self, other: "Rope") -> "Rope":
        if len(self) == 0:
            return other
        if len(other) == 0:
            return self
        return Rope(left=self, right=other)

    def split(self, i: int) -> tuple["Rope", "Rope"]:
        if self.left is None:
            return Rope(self.text[:i]), Rope(self.text[i:])
        if i < self.weight:
            a, b = self.left.split(i)
            return a, b + (self.right or Rope())
        if i == self.weight:
            return self.left, self.right or Rope()
        a, b = self.right.split(i - self.weight)  # type: ignore[union-attr]
        return self.left + a, b

    def insert(self, i: int, s: str) -> "Rope":
        a, b = self.split(i)
        return a + Rope(s) + b

    def delete(self, i: int, j: int) -> "Rope":
        a, _ = self.split(i)
        _, c = self.split(j)
        return a + c

    def __str__(self) -> str:
        if self.left is None:
            return self.text
        return str(self.left) + (str(self.right) if self.right else "")


if __name__ == "__main__":
    r = Rope("Hello") + Rope(", ") + Rope("world")
    assert str(r) == "Hello, world" and r[7] == "w" and len(r) == 12
    r = r.insert(5, " brave new")
    assert str(r) == "Hello brave new, world"
    r = r.delete(5, 15)
    assert str(r) == "Hello, world"
    s = "".join(chr(97 + i % 26) for i in range(500))
    big = Rope()
    for k in range(0, 500, 7):
        big = big + Rope(s[k:k + 7])
    assert str(big) == s and all(big[i] == s[i] for i in range(500))
    for cut in (0, 1, 250, 499, 500):
        a, b = big.split(cut)
        assert str(a) + str(b) == s and len(a) == cut
    print("rope ok:", r)
