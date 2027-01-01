"""Keystroke speed: words per minute, and the fastest rate before adjacent typebars collide."""


def wpm(chars: int, seconds: float) -> float:
    """Standard words per minute (5 characters = 1 word)."""
    return chars / 5 / (seconds / 60)


def min_gap_ms(swing_ms: float = 12.0, recovery_ms: float = 8.0) -> float:
    """Minimum time between strikes of neighbouring bars so the first has cleared the basket."""
    return swing_ms + recovery_ms


def max_wpm(swing_ms: float = 12.0, recovery_ms: float = 8.0) -> float:
    """Theoretical WPM ceiling if every key is a neighbouring-bar pair."""
    return 60000 / min_gap_ms(swing_ms, recovery_ms) / 5


if __name__ == "__main__":
    print("250 chars in 60 s ->", round(wpm(250, 60)), "wpm")
    print("ceiling:", round(max_wpm()), "wpm")
