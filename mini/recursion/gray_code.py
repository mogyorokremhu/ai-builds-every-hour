"""Reflected binary Gray code, generated recursively."""


def gray(n: int) -> list[str]:
    """All n-bit Gray code words in order."""
    if n == 0:
        return [""]
    prev = gray(n - 1)
    return ["0" + w for w in prev] + ["1" + w for w in reversed(prev)]


def adjacent_ok(words: list[str]) -> bool:
    """Check consecutive words differ in exactly one bit."""
    return all(sum(a != b for a, b in zip(x, y)) == 1 for x, y in zip(words, words[1:]))


if __name__ == "__main__":
    g = gray(4)
    print(g)
    assert adjacent_ok(g) and len(set(g)) == 16
