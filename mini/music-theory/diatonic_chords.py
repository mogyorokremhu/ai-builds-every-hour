"""Diatonic triads and Roman-numeral analysis for a major key."""
NOTES = ["C", "C#", "D", "D#", "E", "F", "F#", "G", "G#", "A", "A#", "B"]
MAJOR = (0, 2, 4, 5, 7, 9, 11)
ROMAN = ["I", "ii", "iii", "IV", "V", "vi", "vii°"]
QUAL = ["", "m", "m", "", "", "m", "dim"]


def diatonic(key: str) -> list[str]:
    """Return the seven diatonic triad names of a major key."""
    r = NOTES.index(key)
    return [NOTES[(r + MAJOR[i]) % 12] + QUAL[i] for i in range(7)]


def analyze(key: str, progression: list[str]) -> list[str]:
    """Map chord names to Roman numerals ('?' if not diatonic)."""
    table = dict(zip(diatonic(key), ROMAN))
    return [table.get(c, "?") for c in progression]


if __name__ == "__main__":
    print("G major:", " ".join(diatonic("G")))
    print(analyze("C", ["C", "Am", "F", "G", "Bb"]))
