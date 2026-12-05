"""International maritime signal flags: lookup, spelling and flag-hoist display."""
FLAGS = {
    "A": "Alfa", "B": "Bravo", "C": "Charlie", "D": "Delta", "E": "Echo",
    "F": "Foxtrot", "G": "Golf", "H": "Hotel", "I": "India", "J": "Juliett",
    "K": "Kilo", "L": "Lima", "M": "Mike", "N": "November", "O": "Oscar",
    "P": "Papa", "Q": "Quebec", "R": "Romeo", "S": "Sierra", "T": "Tango",
    "U": "Uniform", "V": "Victor", "W": "Whiskey", "X": "X-ray", "Y": "Yankee",
    "Z": "Zulu",
}
MEANING = {
    "A": "I have a diver down; keep well clear at slow speed",
    "B": "I am taking in or discharging dangerous goods",
    "G": "I require a pilot",
    "H": "I have a pilot on board",
    "O": "Man overboard",
    "P": "All persons should report on board; vessel is about to sail",
    "Q": "My vessel is healthy and I request free pratique",
    "U": "You are running into danger",
    "V": "I require assistance",
    "W": "I require medical assistance",
}


def spell(text: str) -> str:
    return " ".join(FLAGS[c] for c in text.upper() if c in FLAGS)


def hoist(text: str) -> str:
    """Vertical hoist, one flag letter per line, top to bottom."""
    return "\n".join(f"[{c}] {FLAGS[c]}" for c in text.upper() if c in FLAGS)


def meaning(letter: str) -> str:
    return MEANING.get(letter.upper(), "no single-flag meaning in this table")


if __name__ == "__main__":
    print(hoist("OVW"))
    print(spell("sos"))
    print(meaning("o"))
