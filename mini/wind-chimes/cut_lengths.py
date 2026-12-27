"""Cut lengths for a tuned chime set: length scales as 1/sqrt(frequency).

Usage: python cut_lengths.py [reference_length_cm]   (reference tube plays A4 = 440 Hz)
"""
import sys

NOTES = {"C": 0, "D": 2, "E": 4, "G": 7, "A": 9}  # pentatonic, semitones above C4


def freq(note: str, octave: int = 4) -> float:
    """Equal-temperament frequency of a note name."""
    semis = NOTES[note] - 9 + 12 * (octave - 4)
    return 440.0 * 2 ** (semis / 12)


def length_for(f: float, ref_len: float, ref_f: float = 440.0) -> float:
    return ref_len * (ref_f / f) ** 0.5


def main() -> None:
    ref = float(sys.argv[1]) if len(sys.argv) > 1 else 30.0
    for octv in (4, 5):
        for n in "CDEGA":
            f = freq(n, octv)
            print(f"{n}{octv}  {f:7.2f} Hz  cut {length_for(f, ref):5.1f} cm")


if __name__ == "__main__":
    main()
