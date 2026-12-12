"""Grace-note timing: piping gracenotes are a few milliseconds long, not metrical."""


def gracenote_ms(tempo_bpm: int, style: str = "light") -> float:
    """Return gracenote duration in ms; faster tunes shorten the note."""
    base = {"light": 40.0, "heavy": 60.0, "doubling": 90.0}[style]
    return base * (90 / tempo_bpm) ** 0.5


if __name__ == "__main__":
    for style in ("light", "heavy", "doubling"):
        print(style, [f"{gracenote_ms(t, style):.0f}ms" for t in (60, 90, 120)])
