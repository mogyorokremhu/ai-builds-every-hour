"""Monospace 'kerning' demo: tighten or loosen letter spacing in plain text."""
import sys


def space_out(text: str, gap: int = 1) -> str:
    """Insert `gap` spaces between letters of each word (words separated by 3x gap+1)."""
    sep = " " * gap
    words = text.split()
    return (" " * (gap * 3)).join(sep.join(w) for w in words)


def main() -> None:
    text = " ".join(sys.argv[1:]) or "typography is fun"
    for gap in (0, 1, 2):
        print(f"gap={gap}: {space_out(text, gap)}")


if __name__ == "__main__":
    main()
