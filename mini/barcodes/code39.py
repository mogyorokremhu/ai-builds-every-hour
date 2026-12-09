"""Code 39 encoder: prints the bar pattern (n=narrow, w=wide) and an ASCII rendering."""
import sys

# Each symbol: 9 elements (bar,space,bar,...) with 3 wide ones. Pattern string marks wide positions.
PATTERNS = {
    "0": "nnnwwnwnn", "1": "wnnwnnnnw", "2": "nnwwnnnnw", "3": "wnwwnnnnn", "4": "nnnwwnnnw",
    "5": "wnnwwnnnn", "6": "nnwwwnnnn", "7": "nnnwnnwnw", "8": "wnnwnnwnn", "9": "nnwwnnwnn",
    "A": "wnnnnwnnw", "B": "nnwnnwnnw", "C": "wnwnnwnnn", "D": "nnnnwwnnw", "E": "wnnnwwnnn",
    "F": "nnwnwwnnn", "G": "nnnnnwwnw", "H": "wnnnnwwnn", "I": "nnwnnwwnn", "J": "nnnnwwwnn",
    "K": "wnnnnnnww", "L": "nnwnnnnww", "M": "wnwnnnnwn", "N": "nnnnwnnww", "O": "wnnnwnnwn",
    "P": "nnwnwnnwn", "Q": "nnnnnnwww", "R": "wnnnnnwwn", "S": "nnwnnnwwn", "T": "nnnnwnwwn",
    "U": "wwnnnnnnw", "V": "nwwnnnnnw", "W": "wwwnnnnnn", "X": "nwnnwnnnw", "Y": "wwnnwnnnn",
    "Z": "nwwnwnnnn", "-": "nwnnnnwnw", ".": "wwnnnnwnn", " ": "nwwnnnwnn", "*": "nwnnwnwnn",
}


def render(text: str) -> str:
    """ASCII bars: '#' for bars, ' ' for spaces; wide = 3 columns, narrow = 1; one-column gap between symbols."""
    out = []
    for ch in f"*{text.upper()}*":
        if ch not in PATTERNS:
            raise ValueError(f"cannot encode {ch!r}")
        for i, e in enumerate(PATTERNS[ch]):
            out.append(("#" if i % 2 == 0 else " ") * (3 if e == "w" else 1))
        out.append(" ")
    return "".join(out)


if __name__ == "__main__":
    text = " ".join(sys.argv[1:]) or "HELLO-39"
    line = render(text)
    for _ in range(4):
        print(line)
    print(f"*{text.upper()}*")
