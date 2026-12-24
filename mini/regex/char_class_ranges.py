"""Merge character-class ranges into a minimal sorted list and render a regex class; verified vs re."""
import re


def merge(chars: str) -> list[tuple[str, str]]:
    cps = sorted({ord(c) for c in chars})
    out: list[list[int]] = []
    for c in cps:
        if out and c == out[-1][1] + 1:
            out[-1][1] = c
        else:
            out.append([c, c])
    return [(chr(a), chr(b)) for a, b in out]


def render(chars: str) -> str:
    parts = []
    for a, b in merge(chars):
        e = lambda ch: re.escape(ch) if ch in "\\]^-[" else ch
        parts.append(e(a) if a == b else f"{e(a)}-{e(b)}" if ord(b) - ord(a) > 1 else e(a) + e(b))
    return "[" + "".join(parts) + "]"


if __name__ == "__main__":
    import random
    print(render("abcdxyz0123459"))
    rng = random.Random(3)
    alpha = "abcdefghij-]^\\"
    for _ in range(300):
        s = "".join(rng.sample(alpha, rng.randint(1, 8)))
        pat = re.compile(render(s))
        assert all(bool(pat.fullmatch(c)) == (c in s) for c in alpha + "zq"), s
    print("300 random sets: rendered class matches exactly the given characters")
