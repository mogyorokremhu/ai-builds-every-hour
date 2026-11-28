"""Equal-tempered note frequencies (A4 = 440 Hz) and cents difference."""
import math

NAMES = ["C", "C#", "D", "D#", "E", "F", "F#", "G", "G#", "A", "A#", "B"]


def midi_to_freq(midi: int, a4: float = 440.0) -> float:
    """Frequency in Hz of a MIDI note number."""
    return a4 * 2 ** ((midi - 69) / 12)


def name_to_midi(name: str, octave: int) -> int:
    """MIDI number for e.g. ('A', 4) -> 69."""
    return 12 * (octave + 1) + NAMES.index(name)


def cents(f1: float, f2: float) -> float:
    """Cents from f1 to f2."""
    return 1200 * math.log2(f2 / f1)


if __name__ == "__main__":
    for n, o in [("C", 4), ("E", 4), ("G", 4), ("A", 4), ("C", 5)]:
        m = name_to_midi(n, o)
        print(f"{n}{o}: midi {m}, {midi_to_freq(m):.2f} Hz")
    print(f"just fifth vs equal fifth: {cents(midi_to_freq(60) * 1.5, midi_to_freq(67)):+.2f} cents")
