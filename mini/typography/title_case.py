"""Headline-style title case that keeps small words lowercase."""
import sys

SMALL = {"a", "an", "and", "as", "at", "but", "by", "for", "in", "nor", "of", "on", "or", "the", "to", "up", "via"}


def title_case(text: str) -> str:
    words = text.split()
    out = []
    for i, w in enumerate(words):
        lw = w.lower()
        first_or_last = i == 0 or i == len(words) - 1
        if lw in SMALL and not first_or_last:
            out.append(lw)
        elif w.isupper() and len(w) > 1:
            out.append(w)  # keep acronyms
        else:
            out.append(lw[:1].upper() + lw[1:])
    return " ".join(out)


if __name__ == "__main__":
    print(title_case(" ".join(sys.argv[1:]) or "the art of NASA layout and a tale of two fonts"))
