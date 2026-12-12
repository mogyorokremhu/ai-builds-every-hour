"""Spell a triad in root position, first and second inversion with slash names."""
NOTES = ["C", "C#", "D", "D#", "E", "F", "F#", "G", "G#", "A", "A#", "B"]
QUALITY = {"": (0, 4, 7), "m": (0, 3, 7), "dim": (0, 3, 6), "aug": (0, 4, 8)}


def triad(root: str, quality: str = "") -> list[str]:
    r = NOTES.index(root)
    return [NOTES[(r + i) % 12] for i in QUALITY[quality]]


def inversions(root: str, quality: str = "") -> list[tuple[str, list[str]]]:
    """(name, notes bottom-to-top) for root position, 1st and 2nd inversion."""
    t = triad(root, quality)
    label = root + quality
    return [(label, t), (f"{label}/{t[1]}", t[1:] + t[:1]), (f"{label}/{t[2]}", t[2:] + t[:2])]


if __name__ == "__main__":
    for name, notes in inversions("A", "m"):
        print(f"{name:6}", " ".join(notes))
