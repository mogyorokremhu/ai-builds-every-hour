"""Name the interval between two notes (e.g. C to G = perfect fifth)."""
NOTES = ["C", "C#", "D", "D#", "E", "F", "F#", "G", "G#", "A", "A#", "B"]
NAMES = ["unison", "minor 2nd", "major 2nd", "minor 3rd", "major 3rd", "perfect 4th",
         "tritone", "perfect 5th", "minor 6th", "major 6th", "minor 7th", "major 7th"]


def interval(a: str, b: str) -> str:
    return NAMES[(NOTES.index(b) - NOTES.index(a)) % 12]


if __name__ == "__main__":
    for a, b in (("C", "E"), ("C", "G"), ("E", "C"), ("A", "D#")):
        print(f"{a} -> {b}: {interval(a, b)}")
