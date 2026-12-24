"""Relative and parallel minor/major finder for a key name."""
NOTES = ["C", "C#", "D", "D#", "E", "F", "F#", "G", "G#", "A", "A#", "B"]


def relative_minor(major: str) -> str:
    return NOTES[(NOTES.index(major) + 9) % 12]


def relative_major(minor: str) -> str:
    return NOTES[(NOTES.index(minor) + 3) % 12]


if __name__ == "__main__":
    for k in ("C", "G", "D#"):
        print(f"{k} major <-> {relative_minor(k)} minor")
    print(f"A minor -> {relative_major('A')} major")
