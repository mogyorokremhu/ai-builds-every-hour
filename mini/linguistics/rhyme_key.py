"""Crude rhyme key from spelling: the last vowel group plus everything after it."""
import re


def rhyme_key(word: str) -> str:
    """'light' -> 'ight', 'cat' -> 'at'. A trailing silent 'e' is dropped first when it follows a consonant."""
    w = re.sub(r"[^a-z]", "", word.lower())
    if len(w) > 2 and w.endswith("e") and w[-2] not in "aeiouy":
        w = w[:-1]
    m = list(re.finditer(r"[aeiouy]+", w))
    return w[m[-1].start():] if m else w


def rhymes(a: str, b: str) -> bool:
    return a.lower() != b.lower() and rhyme_key(a) == rhyme_key(b)


def group_rhymes(words: list[str]) -> list[list[str]]:
    groups: dict[str, list[str]] = {}
    for w in words:
        groups.setdefault(rhyme_key(w), []).append(w)
    return [g for g in groups.values() if len(g) > 1]


if __name__ == "__main__":
    ws = ["cat", "hat", "mat", "light", "night", "bake", "lake", "dog"]
    print(group_rhymes(ws))
    assert rhyme_key("light") == "ight" and rhyme_key("bake") == "ak"
    assert rhymes("cat", "hat") and not rhymes("cat", "dog") and not rhymes("cat", "cat")
    assert group_rhymes(ws) == [["cat", "hat", "mat"], ["light", "night"], ["bake", "lake"]]
    print("ok")
