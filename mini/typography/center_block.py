"""Center, left- or right-align a block of text to a given width.

Usage: python center_block.py [width]
"""
import sys
import textwrap


def align_block(text: str, width: int = 40, mode: str = "center") -> str:
    """Wrap text to width and align each line (center/left/right)."""
    out = []
    for line in textwrap.wrap(text, width):
        out.append({"center": line.center, "left": line.ljust, "right": line.rjust}[mode](width).rstrip())
    return "\n".join(out)


if __name__ == "__main__":
    w = int(sys.argv[1]) if len(sys.argv) > 1 else 40
    sample = "Good typography is invisible; bad typography is everywhere."
    for m in ("left", "center", "right"):
        print(f"[{m}]")
        print(align_block(sample, w, m))
        print()
