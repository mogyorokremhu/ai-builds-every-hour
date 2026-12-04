"""Smooth voice leading: choose chord inversions minimizing total semitone movement."""
import itertools

NOTES = ["C", "C#", "D", "D#", "E", "F", "F#", "G", "G#", "A", "A#", "B"]


def distance(a: tuple[int, ...], b: tuple[int, ...]) -> int:
    """Total semitone movement between two voicings (MIDI numbers)."""
    return sum(abs(x - y) for x, y in zip(a, b))


def voicings(pcs: list[int], low: int = 55, high: int = 76) -> list[tuple[int, ...]]:
    """All ordered voicings of the pitch classes inside [low, high]."""
    opts = [[n for n in range(low, high + 1) if n % 12 == p] for p in pcs]
    out = []
    for combo in itertools.product(*opts):
        out.append(tuple(sorted(combo)))
    return sorted(set(out))


def smooth(chords: list[list[int]]) -> list[tuple[int, ...]]:
    """Greedy smooth path through a chord progression."""
    cur = min(voicings(chords[0]), key=lambda v: abs(sum(v) / len(v) - 64))
    path = [cur]
    for pcs in chords[1:]:
        cur = min(voicings(pcs), key=lambda v: distance(cur, v))
        path.append(cur)
    return path


if __name__ == "__main__":
    prog = [[0, 4, 7], [5, 9, 0], [7, 11, 2], [0, 4, 7]]
    for v in smooth(prog):
        print(" ".join(NOTES[n % 12] + str(n // 12 - 1) for n in v))
