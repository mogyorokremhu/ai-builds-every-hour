"""Count bars and beats for pipe tunes: total length in seconds from time signature, bars and tempo."""

SIGNATURES = {"2/4": (2, 1.0), "4/4": (4, 1.0), "6/8": (2, 1.5), "9/8": (3, 1.5), "3/4": (3, 1.0)}


def tune_seconds(sig: str, bars: int, bpm: float, repeats: int = 1) -> float:
    """Duration; `bpm` counts the main beat (a dotted crotchet in compound time)."""
    beats, _ = SIGNATURES[sig]
    return bars * beats * repeats * 60.0 / bpm


if __name__ == "__main__":
    for sig, bars, bpm, rep in (("2/4", 8, 76, 2), ("6/8", 8, 100, 2), ("9/8", 8, 70, 2), ("4/4", 16, 66, 2)):
        s = tune_seconds(sig, bars, bpm, rep)
        print(f"{sig} {bars} bars x{rep} at {bpm} bpm: {s:5.1f} s")
