"""Nashville number system: convert chord charts between keys."""
NOTES = ["C", "C#", "D", "D#", "E", "F", "F#", "G", "G#", "A", "A#", "B"]
DEG = {0: "1", 2: "2", 4: "3", 5: "4", 7: "5", 9: "6", 11: "7"}
INV = {v: k for k, v in DEG.items()}


def to_numbers(key: str, chords: list[str]) -> list[str]:
    """Convert chord names (root + suffix) to Nashville numbers."""
    k = NOTES.index(key)
    out = []
    for c in chords:
        root = c[:2] if len(c) > 1 and c[1] == "#" else c[:1]
        suffix = c[len(root):]
        d = (NOTES.index(root) - k) % 12
        out.append(DEG.get(d, "?") + suffix)
    return out


def from_numbers(key: str, nums: list[str]) -> list[str]:
    """Convert Nashville numbers back to chord names in a key."""
    k = NOTES.index(key)
    return [NOTES[(k + INV[n[0]]) % 12] + n[1:] for n in nums]


if __name__ == "__main__":
    nums = to_numbers("G", ["G", "Em", "C", "D"])
    print(nums)
    print(from_numbers("E", nums))
