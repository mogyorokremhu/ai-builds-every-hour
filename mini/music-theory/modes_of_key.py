"""List the seven modes that share the notes of one major scale."""
NOTES = ["C", "C#", "D", "D#", "E", "F", "F#", "G", "G#", "A", "A#", "B"]
STEPS = [2, 2, 1, 2, 2, 2, 1]
MODES = ["Ionian", "Dorian", "Phrygian", "Lydian", "Mixolydian", "Aeolian", "Locrian"]


def major_scale(tonic: str) -> list[str]:
    i = NOTES.index(tonic)
    out = [tonic]
    for s in STEPS[:-1]:
        i = (i + s) % 12
        out.append(NOTES[i])
    return out


def modes(tonic: str) -> dict[str, list[str]]:
    """Each mode name -> its seven notes (rotations of the parent scale)."""
    scale = major_scale(tonic)
    return {m: scale[i:] + scale[:i] for i, m in enumerate(MODES)}


if __name__ == "__main__":
    for name, notes in modes("C").items():
        print(f"{name:11}", " ".join(notes))
