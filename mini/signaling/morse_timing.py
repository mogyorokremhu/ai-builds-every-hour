"""Morse timing: convert text to on/off pulse units and a waveform strip."""
MORSE = {
    "A": ".-", "B": "-...", "C": "-.-.", "D": "-..", "E": ".", "F": "..-.",
    "G": "--.", "H": "....", "I": "..", "J": ".---", "K": "-.-", "L": ".-..",
    "M": "--", "N": "-.", "O": "---", "P": ".--.", "Q": "--.-", "R": ".-.",
    "S": "...", "T": "-", "U": "..-", "V": "...-", "W": ".--", "X": "-..-",
    "Y": "-.--", "Z": "--..", "0": "-----", "1": ".----", "2": "..---",
    "3": "...--", "4": "....-", "5": ".....", "6": "-....", "7": "--...",
    "8": "---..", "9": "----.",
}


def pulses(text: str) -> str:
    """Standard timing: dot=1 on, dash=3 on, gaps 1/3/7 off. '1'=on, '0'=off."""
    words = []
    for word in text.upper().split():
        letters = []
        for ch in word:
            if ch in MORSE:
                letters.append("0".join("1" if s == "." else "111" for s in MORSE[ch]))
        words.append("000".join(letters))
    return "0000000".join(words)


def units(text: str) -> int:
    return len(pulses(text))


def seconds(text: str, wpm: float = 20.0) -> float:
    """PARIS standard: one unit = 1.2 / wpm seconds."""
    return units(text) * 1.2 / wpm


def strip(text: str) -> str:
    return pulses(text).replace("1", "#").replace("0", "_")


if __name__ == "__main__":
    t = "PARIS"
    print(strip("SOS"))
    print(units(t) + 7, "units incl. word gap (PARIS = 50)")
    print(f"'CQ DX' at 15 wpm: {seconds('CQ DX', 15):.2f}s")
