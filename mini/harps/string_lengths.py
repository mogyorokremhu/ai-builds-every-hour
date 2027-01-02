"""Ideal string lengths for a diatonic harp, each note scaled from the lowest string."""


def lengths(base_length_m: float, semitones: list[int]) -> list[float]:
    """Same tension and density: length is inversely proportional to frequency."""
    return [base_length_m / 2 ** (s / 12) for s in semitones]


if __name__ == "__main__":
    major = [0, 2, 4, 5, 7, 9, 11, 12]
    for s, l in zip(major, lengths(1.4, major)):
        print(f"+{s:2d} semitones: {l:.3f} m")
