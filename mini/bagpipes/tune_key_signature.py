"""Highland pipes play a fixed 9-note scale; check which tune notes fit and which are out of range."""

CHANTER = ["G", "A", "B", "C#", "D", "E", "F#", "G'", "A'"]  # low G .. high A (treated as the pipes' nine notes)


def out_of_range(tune: list[str]) -> list[str]:
    """Notes in the tune that the chanter cannot play."""
    return [n for n in tune if n not in CHANTER]


def lowest_highest(tune: list[str]) -> tuple[str, str]:
    idx = [CHANTER.index(n) for n in tune if n in CHANTER]
    return CHANTER[min(idx)], CHANTER[max(idx)]


if __name__ == "__main__":
    tune = ["A", "B", "C#", "D", "E", "F#", "A'", "D#"]
    bad = out_of_range(tune)
    print("unplayable:", bad or "none")
    print("range:", *lowest_highest([n for n in tune if n not in bad]))
    assert bad == ["D#"]
    assert lowest_highest(["B", "A'"]) == ("B", "A'")
