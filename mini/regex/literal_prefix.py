"""Extract the required literal prefix of simple regexes and use it to prefilter text lines."""
import re

META = set('.^$*+?{}[]\\|()')


def literal_prefix(pattern: str) -> str:
    """Longest literal prefix every match must start with (stops at metachars/quantifiers)."""
    out = []
    i = 0
    while i < len(pattern):
        c = pattern[i]
        if c in META:
            break
        nxt = pattern[i + 1] if i + 1 < len(pattern) else ''
        if nxt in ('*', '?', '{'):  # this char is optional/repeated: not required
            break
        out.append(c)
        i += 1
    return ''.join(out)


def prefiltered_search(pattern: str, lines: list[str]) -> list[str]:
    pre = literal_prefix(pattern)
    rx = re.compile(pattern)
    return [l for l in lines if (not pre or pre in l) and rx.search(l)]


if __name__ == '__main__':
    assert literal_prefix(r"error: \d+") == "error: "
    assert literal_prefix(r"ab*c") == "a"
    assert literal_prefix(r"(x|y)z") == ""
    assert literal_prefix(r"hello") == "hello"
    lines = ["error: 42", "warn: 7", "error: x", "an error: 9"]
    got = prefiltered_search(r"error: \d+", lines)
    assert got == [l for l in lines if re.search(r"error: \d+", l)]
    print(got)
    print("all checks passed")
