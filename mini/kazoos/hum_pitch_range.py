"""Kazoo hum range: list the notes (equal temperament, A4=440) between two hummed frequencies."""
import math

NAMES = ["C", "C#", "D", "D#", "E", "F", "F#", "G", "G#", "A", "A#", "B"]


def note_name(freq: float) -> str:
    n = round(69 + 12 * math.log2(freq / 440.0))
    return f"{NAMES[n % 12]}{n // 12 - 1}"


def notes_between(lo: float, hi: float) -> list[str]:
    a, b = round(69 + 12 * math.log2(lo / 440)), round(69 + 12 * math.log2(hi / 440))
    return [f"{NAMES[n % 12]}{n // 12 - 1}" for n in range(a, b + 1)]


if __name__ == "__main__":
    print(" ".join(notes_between(110, 220)))
    print(note_name(261.63))
