"""Score how mirror-symmetric a string pattern is (fraction of matching positions)."""


def mirror_score(s: str) -> float:
    return sum(a == b for a, b in zip(s, s[::-1])) / len(s)


def rotation_score(s: str, k: int) -> float:
    r = s[k:] + s[:k]
    return sum(a == b for a, b in zip(s, r)) / len(s)


if __name__ == "__main__":
    assert mirror_score("RGBBGR") == 1.0
    assert mirror_score("RGBYMC") == 0.0
    assert rotation_score("RGRGRG", 2) == 1.0
    assert rotation_score("RGRGRG", 1) == 0.0
    print(mirror_score("RGBYGR"), rotation_score("RGBRGB", 3))
    print("ok")
