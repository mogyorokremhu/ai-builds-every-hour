"""Score how ragged the right edge of a paragraph is (lower = tidier)."""
import sys
import textwrap


def rag_score(lines: list[str]) -> float:
    """Mean absolute difference between neighbouring line lengths (last line ignored)."""
    body = [len(l) for l in lines[:-1]]
    if len(body) < 2:
        return 0.0
    return sum(abs(a - b) for a, b in zip(body, body[1:])) / (len(body) - 1)


def best_width(text: str, lo: int = 20, hi: int = 60) -> tuple[int, float]:
    best = min(range(lo, hi + 1), key=lambda w: (rag_score(textwrap.wrap(text, w)), w))
    return best, rag_score(textwrap.wrap(text, best))


if __name__ == "__main__":
    text = " ".join(sys.argv[1:]) or ("Good typography is invisible: the reader notices the words, "
                                       "never the gaps between them or the jagged edge at the right.")
    w, s = best_width(text)
    print(f"tidiest width: {w} (rag score {s:.2f})")
    print("\n".join(textwrap.wrap(text, w)))
