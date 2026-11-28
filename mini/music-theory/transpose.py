"""Transpose a melody (list of note names) by a number of semitones."""
SHARP = ["C", "C#", "D", "D#", "E", "F", "F#", "G", "G#", "A", "A#", "B"]
FLATS = ["C", "Db", "D", "Eb", "E", "F", "Gb", "G", "Ab", "A", "Bb", "B"]
ALIAS = {n: i for i, n in enumerate(SHARP)} | {n: i for i, n in enumerate(FLATS)}


def transpose(notes: list[str], semitones: int, flats: bool = False) -> list[str]:
    """Shift every note by `semitones` (may be negative)."""
    table = FLATS if flats else SHARP
    return [table[(ALIAS[n] + semitones) % 12] for n in notes]


if __name__ == "__main__":
    tune = ["C", "C", "G", "G", "A", "A", "G"]
    for s in (0, 2, 5, -3):
        print(f"{s:+d}:", " ".join(transpose(tune, s, flats=s < 0)))
