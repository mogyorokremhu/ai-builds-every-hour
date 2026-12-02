"""Detect the rhyme scheme (ABAB...) of a poem using last-word endings.

Two words rhyme if they share the same trailing vowel group + following consonants.
Usage: python rhyme_scheme.py            (analyzes a built-in quatrain pair)
"""
import re

SAMPLE = """Roses are red and the sky is blue
The morning is bright and the grass has dew
Sugar is sweet and so are you
I wrote this verse for something to do"""


def ending(word: str) -> str:
    w = re.sub(r"[^a-z]", "", word.lower())
    w = re.sub(r"^y(?=.)", "", w)
    w = re.sub(r"(ue|ew|oo|ou|o)$", "u", w)  # blue/dew/too/you/do all sound like "u"
    m = re.search(r"[aeiouy]+[^aeiouy]*e?$", w)
    return m.group(0) if m else w


def rhyme_scheme(poem: str) -> str:
    labels: dict[str, str] = {}
    out = []
    for line in poem.strip().splitlines():
        words = line.split()
        if not words:
            continue
        key = ending(words[-1])
        if key not in labels:
            labels[key] = chr(ord("A") + len(labels))
        out.append(labels[key])
    return "".join(out)


if __name__ == "__main__":
    print(SAMPLE)
    print("Scheme:", rhyme_scheme(SAMPLE))
