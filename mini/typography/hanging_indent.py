"""Hanging-indent paragraphs: first line flush, the rest indented (bibliography style)."""
import sys
import textwrap


def hang(text: str, width: int = 50, indent: int = 4) -> str:
    return textwrap.fill(text, width=width, subsequent_indent=" " * indent)


if __name__ == "__main__":
    refs = sys.argv[1:] or [
        "Knuth, D. E. and Plass, M. F. (1981). Breaking paragraphs into lines. Software: Practice and Experience, 11(11), 1119-1184.",
        "Bringhurst, R. (1992). The Elements of Typographic Style. Hartley & Marks.",
    ]
    for r in refs:
        print(hang(r))
        print()
