"""Limerick checker: AABBA rhyme (by word ending) and 5 lines with long A lines.

Usage: python limerick.py   (checks a built-in sample)
"""
import re
from syllables import line_syllables


def ending(line: str, n: int = 2) -> str:
    w = re.sub(r"[^a-z]", "", line.lower().split()[-1])
    return w[-n:]


def is_limerick(lines: list[str]) -> bool:
    if len(lines) != 5:
        return False
    a = [ending(lines[i]) for i in (0, 1, 4)]
    b = [ending(lines[i]) for i in (2, 3)]
    rhymes = len(set(a)) == 1 and len(set(b)) == 1 and a[0] != b[0]
    long_a = all(line_syllables(lines[i]) >= 7 for i in (0, 1, 4))
    return rhymes and long_a


if __name__ == "__main__":
    sample = [
        "There once was a cat from Nantucket",
        "Who carried his lunch in a bucket",
        "He fell in the bay",
        "And swam all the day",
        "Said the tale of the cat from Nantucket",
    ]
    print(is_limerick(sample))
