"""Recursively split a string into all palindromic partitions."""


def palindrome_partitions(s: str) -> list[list[str]]:
    """Every way to cut s into pieces that each read the same backwards."""
    if not s:
        return [[]]
    out: list[list[str]] = []
    for i in range(1, len(s) + 1):
        head = s[:i]
        if head == head[::-1]:
            out += [[head] + tail for tail in palindrome_partitions(s[i:])]
    return out


if __name__ == "__main__":
    parts = palindrome_partitions("aab")
    print(parts)
    assert parts == [["a", "a", "b"], ["aa", "b"]]
