"""Wrap text into a box drawn with a chosen border style.

Usage: python box_text.py [single|double|round|ascii] [text...]
"""
import sys
import textwrap

STYLES = {
    "single": "┌┐└┘─│",
    "double": "╔╗╚╝═║",
    "round": "╭╮╰╯─│",
    "ascii": "++++-|",
}


def box(text: str, width: int = 40, style: str = "single") -> str:
    """Return text wrapped to width and surrounded by a border."""
    tl, tr, bl, br, h, v = STYLES[style]
    lines = textwrap.wrap(text, width) or [""]
    inner = max(len(l) for l in lines)
    out = [tl + h * (inner + 2) + tr]
    out += [f"{v} {l.ljust(inner)} {v}" for l in lines]
    out.append(bl + h * (inner + 2) + br)
    return "\n".join(out)


if __name__ == "__main__":
    st = sys.argv[1] if len(sys.argv) > 1 and sys.argv[1] in STYLES else "round"
    rest = sys.argv[2:] if st == (sys.argv[1] if len(sys.argv) > 1 else "") else sys.argv[1:]
    print(box(" ".join(rest) or "Typography is the art of arranging type.", 30, st))
