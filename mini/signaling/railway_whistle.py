"""Railway whistle codes (North American style): L = long, S = short."""
CODES = {
    "S S": "Acknowledge signal",
    "L": "Approaching station / apply brakes",
    "L L S L": "Approaching public crossing at grade",
    "S S S": "Train is backing up",
    "L L": "Release brakes, proceed",
}


def decode(pattern: str) -> str:
    return CODES.get(" ".join(pattern.upper().replace("-", " ").split()), "Unknown signal")


def seconds(pattern: str, long_s: float = 3.0, short_s: float = 0.7, gap_s: float = 0.5) -> float:
    blasts = pattern.upper().split()
    return sum(long_s if b == "L" else short_s for b in blasts) + gap_s * max(len(blasts) - 1, 0)


if __name__ == "__main__":
    for p in CODES:
        print("%-9s %5.1fs  %s" % (p, seconds(p), CODES[p]))
    print(decode("l l s l"))
