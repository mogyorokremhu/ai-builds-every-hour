"""Flag semaphore: encode text as arm-angle pairs and draw simple figures."""
# Angles in degrees clockwise from straight down; each letter is a sorted pair.
CODE = {
    "A": (0, 45), "B": (0, 90), "C": (0, 135), "D": (0, 180), "E": (0, 315),
    "F": (0, 270), "G": (0, 225), "H": (45, 90), "I": (45, 135), "K": (45, 180),
    "L": (45, 225), "M": (45, 270), "N": (45, 315), "O": (90, 135), "P": (90, 180),
    "Q": (90, 225), "R": (90, 270), "S": (90, 315), "T": (135, 180), "U": (135, 225),
    "V": (180, 270), "W": (225, 270), "X": (225, 315), "Y": (135, 315), "J": (180, 315),
    "Z": (135, 270),
}
assert len(set(CODE.values())) == len(CODE), "duplicate semaphore position"

ARROWS = {0: "|", 45: "/", 90: "-", 135: "\\", 180: "|", 225: "/", 270: "-", 315: "\\"}


def encode(text: str) -> list[tuple[str, tuple[int, int]]]:
    """Return (letter, (angle, angle)) for each letter in text."""
    return [(c, CODE[c]) for c in text.upper() if c in CODE]


def draw(letter: str) -> str:
    a, b = CODE[letter.upper()]
    return f"{letter.upper()}: {ARROWS[a]}O{ARROWS[b]}  arms at {a} and {b} deg"


if __name__ == "__main__":
    for c, _ in encode("sos hello"):
        print(draw(c))
