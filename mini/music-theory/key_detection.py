"""Guess the major key of a melody by scoring how many notes fit each key."""
NOTES = ["C", "C#", "D", "D#", "E", "F", "F#", "G", "G#", "A", "A#", "B"]
MAJOR = {0, 2, 4, 5, 7, 9, 11}


def key_scores(melody: list[str]) -> dict[str, int]:
    """Count of melody notes inside each major key's scale."""
    pcs = [NOTES.index(n) for n in melody]
    return {NOTES[t]: sum((p - t) % 12 in MAJOR for p in pcs) for t in range(12)}


def detect(melody: list[str]) -> str:
    """Best major key; ties go to the key whose tonic appears most, then first/last note."""
    s = key_scores(melody)
    best = max(s.values())
    cands = [k for k, v in s.items() if v == best]
    return max(cands, key=lambda k: (melody.count(k), melody[-1] == k, melody[0] == k))


if __name__ == "__main__":
    print(detect(["G", "A", "B", "D", "E", "F#", "G"]))
    print(detect(["C", "D", "E", "F", "G", "A", "B", "C"]))
