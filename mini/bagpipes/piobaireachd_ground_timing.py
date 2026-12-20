"""Beat counts for a pibroch ground: scale the note lengths of a phrase to a chosen total duration."""


def scale_phrase(beats: list[float], total_seconds: float) -> list[float]:
    """Return seconds per note so that the phrase lasts total_seconds, keeping proportions."""
    s = sum(beats)
    return [b / s * total_seconds for b in beats]


if __name__ == "__main__":
    phrase = [4, 2, 3, 1, 4, 2]
    for sec, b in zip(scale_phrase(phrase, 12.0), phrase):
        print(f"{b:>3} beats -> {sec:5.2f} s")
