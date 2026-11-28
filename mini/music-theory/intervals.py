"""Interval names, sizes and inversions between two note names."""
NOTES = ["C", "C#", "D", "D#", "E", "F", "F#", "G", "G#", "A", "A#", "B"]
FLAT = {"Db": "C#", "Eb": "D#", "Gb": "F#", "Ab": "G#", "Bb": "A#"}
NAMES = ["unison", "minor 2nd", "major 2nd", "minor 3rd", "major 3rd", "perfect 4th",
         "tritone", "perfect 5th", "minor 6th", "major 6th", "minor 7th", "major 7th"]


def pitch_class(note: str) -> int:
    """Return 0-11 for a note name such as 'C', 'F#' or 'Bb'."""
    return NOTES.index(FLAT.get(note, note))


def interval(a: str, b: str) -> tuple[int, str]:
    """Ascending interval in semitones (0-11) and its name from a up to b."""
    n = (pitch_class(b) - pitch_class(a)) % 12
    return n, NAMES[n]


def invert(n: int) -> tuple[int, str]:
    """Inversion of an interval of n semitones."""
    m = (12 - n) % 12
    return m, NAMES[m]


if __name__ == "__main__":
    for a, b in [("C", "E"), ("C", "G"), ("A", "C"), ("Bb", "E"), ("D", "C")]:
        n, name = interval(a, b)
        print(f"{a}->{b}: {n} semitones, {name}; inverted: {invert(n)[1]}")
