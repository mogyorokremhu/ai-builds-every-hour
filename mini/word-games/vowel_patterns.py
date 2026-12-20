"""Group words by their consonant/vowel shape (e.g. 'banana' -> CVCVCV) and find odd ones out."""
from __future__ import annotations
from collections import Counter, defaultdict

WORDS = """banana cabana potato tomato audio queue rhythm strengths sky cry banal canal
lemon melon salad ballad idea area alive olive""".split()
VOWELS = set("aeiou")


def shape(word: str) -> str:
    return "".join("V" if c in VOWELS else "C" for c in word.lower())


def by_shape(words: list[str]) -> dict[str, list[str]]:
    d: dict[str, list[str]] = defaultdict(list)
    for w in words:
        d[shape(w)].append(w)
    return dict(d)


def longest_run(word: str, kind: str) -> int:
    best = cur = 0
    for ch in shape(word):
        cur = cur + 1 if ch == kind else 0
        best = max(best, cur)
    return best


if __name__ == "__main__":
    for s, ws in sorted(by_shape(WORDS).items(), key=lambda kv: -len(kv[1])):
        print(f"{s:12} {' '.join(ws)}")
    print("vowelless:", [w for w in WORDS if "V" not in shape(w)])
    print("longest consonant run:", max(WORDS, key=lambda w: longest_run(w, "C")))
    print("shape counts:", Counter(len(shape(w)) for w in WORDS).most_common(3))
