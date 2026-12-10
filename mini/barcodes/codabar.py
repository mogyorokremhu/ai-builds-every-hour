"""Codabar encoder (libraries, blood banks, parcels): start/stop A-D, ASCII bar rendering."""
import sys

# 7 elements per symbol (bar,space,...); 'w' = wide.
PATTERNS = {
    "0": "nnnnnww", "1": "nnnnwwn", "2": "nnnwnnw", "3": "wwnnnnn", "4": "nnwnnwn",
    "5": "wnnnnwn", "6": "nwnnnnw", "7": "nwnnwnn", "8": "nwwnnnn", "9": "wnnwnnn",
    "-": "nnnwwnn", "$": "nnwwnnn", ":": "wnnnwnw", "/": "wnwnnnw", ".": "wnwnwnw",
    "+": "nnwnwnw", "A": "nnwwnwn", "B": "nwnwnnw", "C": "nnnwnww", "D": "nnnwwwn",
}


def normalise(text: str) -> str:
    """Add default A...A start/stop if missing and validate."""
    t = text.upper()
    if not (t[:1] in "ABCD" and t[-1:] in "ABCD" and len(t) >= 2):
        t = "A" + t + "A"
    for i, ch in enumerate(t):
        if ch not in PATTERNS:
            raise ValueError(f"cannot encode {ch!r}")
        if ch in "ABCD" and 0 < i < len(t) - 1:
            raise ValueError("A-D only allowed as start/stop")
    return t


def render(text: str, wide: int = 3) -> str:
    out = []
    for ch in normalise(text):
        for i, e in enumerate(PATTERNS[ch]):
            out.append(("#" if i % 2 == 0 else " ") * (wide if e == "w" else 1))
        out.append(" ")  # inter-character gap
    return "".join(out).rstrip()


def width(text: str, wide: int = 3) -> int:
    return len(render(text, wide))


if __name__ == "__main__":
    s = sys.argv[1] if len(sys.argv) > 1 else "B1234-5C"
    print(normalise(s), "->", width(s), "modules wide")
    print(render(s))
