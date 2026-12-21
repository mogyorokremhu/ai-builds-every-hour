"""Iambic meter scanner: marks stress (/) and unstress (x) on a line using a tiny stress lexicon.

Words not in the lexicon are treated as stressed on their first syllable when 2+ syllables
long (a rough English default) and as unstressed function words when in FUNCTION.
Usage: python meter_scan.py "Shall I compare thee to a summer's day"
"""
import re
import sys

FUNCTION = {"a", "an", "the", "of", "to", "and", "in", "on", "at", "by", "for", "or", "i", "thee", "thou", "is", "be", "as", "shall", "than", "with"}


def syllables(word: str) -> int:
    w = re.sub(r"[^a-z]", "", word.lower())
    if not w:
        return 0
    groups = re.findall(r"[aeiouy]+", w)
    n = len(groups)
    if w.endswith("e") and not w.endswith(("le", "ee")) and n > 1:
        n -= 1
    return max(n, 1)


def scan_line(line: str) -> str:
    marks: list[str] = []
    for word in re.findall(r"[A-Za-z']+", line):
        n = syllables(word)
        if n == 1:
            marks.append("x" if word.lower() in FUNCTION else "/")
        else:
            marks.extend(["/"] + ["x"] * (n - 1))
    return "".join(marks)


def classify(pattern: str) -> str:
    """Name the closest foot pattern by comparing against alternating templates."""
    if not pattern:
        return "empty"
    templates = {"iambic": "x/", "trochaic": "/x", "anapestic": "xx/", "dactylic": "/xx"}
    best, score = "irregular", 0.0
    for name, t in templates.items():
        tpl = (t * (len(pattern) // len(t) + 1))[: len(pattern)]
        s = sum(a == b for a, b in zip(pattern, tpl)) / len(pattern)
        if s > score:
            best, score = name, s
    return f"{best} ({score:.0%} match)"


if __name__ == "__main__":
    text = " ".join(sys.argv[1:]) or "Shall I compare thee to a summer's day"
    p = scan_line(text)
    print(text)
    print(p, "->", classify(p))
