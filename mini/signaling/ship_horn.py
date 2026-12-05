"""Ship horn signals (COLREG rule 34): short = ~1 s, prolonged = 4-6 s."""
SIGNALS = {
    ".": "I am altering my course to starboard",
    "..": "I am altering my course to port",
    "...": "My engines are going astern",
    "-": "Power-driven vessel underway in restricted visibility",
    ".....": "Danger / doubt your intentions",
}


def render(pattern: str) -> str:
    """Draw a horn pattern as a sound strip: '.' -> '#', '-' -> '#####'."""
    return "  ".join("#" if c == "." else "#####" for c in pattern)


def duration_s(pattern: str) -> float:
    """Total time: short 1 s, prolonged 5 s, 1 s gap between blasts."""
    on = sum(1 if c == "." else 5 for c in pattern)
    return on + max(len(pattern) - 1, 0)


if __name__ == "__main__":
    for p, meaning in SIGNALS.items():
        print("%-6s %-24s %4.0fs  %s" % (p, render(p), duration_s(p), meaning))
