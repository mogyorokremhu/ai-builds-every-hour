"""Carriage return: bell-warning column and line wrap for a typewriter with a margin bell."""


def typeset(text: str, width: int = 40, bell_at: int = 5) -> list[str]:
    """Wrap text greedily; mark with `*` the line where the bell would ring (bell_at columns before margin)."""
    lines, cur = [], ""
    for word in text.split():
        if len(cur) + (1 if cur else 0) + len(word) > width:
            lines.append(cur)
            cur = word
        else:
            cur = f"{cur} {word}".strip()
    if cur:
        lines.append(cur)
    return [f"{ln:<{width}}{'*' if len(ln) >= width - bell_at else ' '}|" for ln in lines]


if __name__ == "__main__":
    sample = "It was a bright cold day in April, and the clocks were striking thirteen on the old machine."
    print("\n".join(typeset(sample)))
    print("(* = bell rang on this line)")
