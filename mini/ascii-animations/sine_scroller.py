#!/usr/bin/env python3
"""Sine scroller: a message scrolls right-to-left, riding a sine wave (demoscene classic).

Usage: python sine_scroller.py [--text "HELLO WORLD"] [--frames N] [--fps 20] [--no-color]
"""
import argparse
import math
import sys
import time

FONT = {
    "A": [" ### ", "#   #", "#####", "#   #", "#   #"], "B": ["#### ", "#   #", "#### ", "#   #", "#### "],
    "C": [" ####", "#    ", "#    ", "#    ", " ####"], "D": ["#### ", "#   #", "#   #", "#   #", "#### "],
    "E": ["#####", "#    ", "#### ", "#    ", "#####"], "F": ["#####", "#    ", "#### ", "#    ", "#    "],
    "G": [" ####", "#    ", "#  ##", "#   #", " ####"], "H": ["#   #", "#   #", "#####", "#   #", "#   #"],
    "I": ["#####", "  #  ", "  #  ", "  #  ", "#####"], "J": ["  ###", "   # ", "   # ", "#  # ", " ##  "],
    "K": ["#   #", "#  # ", "###  ", "#  # ", "#   #"], "L": ["#    ", "#    ", "#    ", "#    ", "#####"],
    "M": ["#   #", "## ##", "# # #", "#   #", "#   #"], "N": ["#   #", "##  #", "# # #", "#  ##", "#   #"],
    "O": [" ### ", "#   #", "#   #", "#   #", " ### "], "P": ["#### ", "#   #", "#### ", "#    ", "#    "],
    "Q": [" ### ", "#   #", "# # #", "#  # ", " ## #"], "R": ["#### ", "#   #", "#### ", "#  # ", "#   #"],
    "S": [" ####", "#    ", " ### ", "    #", "#### "], "T": ["#####", "  #  ", "  #  ", "  #  ", "  #  "],
    "U": ["#   #", "#   #", "#   #", "#   #", " ### "], "V": ["#   #", "#   #", "#   #", " # # ", "  #  "],
    "W": ["#   #", "#   #", "# # #", "## ##", "#   #"], "X": ["#   #", " # # ", "  #  ", " # # ", "#   #"],
    "Y": ["#   #", " # # ", "  #  ", "  #  ", "  #  "], "Z": ["#####", "   # ", "  #  ", " #   ", "#####"],
    "!": ["  #  ", "  #  ", "  #  ", "     ", "  #  "], " ": ["     "] * 5,
}


def build_columns(text):
    """Return the message as a list of 5-char-high columns (strings top to bottom)."""
    cols = []
    for ch in text.upper():
        glyph = FONT.get(ch, FONT[" "])
        for x in range(5):
            cols.append("".join(glyph[r][x] for r in range(5)))
        cols.append(" " * 5)
    return cols


def frame(cols, t, width, height, color):
    canvas = [[" "] * width for _ in range(height)]
    offset = int(t * 12)
    for sx in range(width):
        col = cols[(sx + offset) % len(cols)]
        y0 = int((height - 5) / 2 + math.sin(sx * 0.18 + t * 3) * (height - 7) / 2)
        for r, c in enumerate(col):
            if c == "#" and 0 <= y0 + r < height:
                canvas[y0 + r][sx] = "#"
    out = []
    for y, row in enumerate(canvas):
        line = "".join(row)
        if color:
            line = f"\x1b[38;5;{17 + (y * 36) // height * 1 + 36}m{line}\x1b[0m"
        out.append(line)
    return "\n".join(out)


def main():
    p = argparse.ArgumentParser()
    p.add_argument("--text", default="HELLO FROM THE AI BUILDS EVERY HOUR REPO!")
    p.add_argument("--frames", type=int, default=0)
    p.add_argument("--fps", type=float, default=20)
    p.add_argument("--width", type=int, default=72)
    p.add_argument("--height", type=int, default=16)
    p.add_argument("--no-color", action="store_true")
    a = p.parse_args()
    cols = build_columns(a.text + "   ")
    n = 0
    try:
        while a.frames == 0 or n < a.frames:
            sys.stdout.write("\x1b[H\x1b[2J" + frame(cols, n / a.fps, a.width, a.height, not a.no_color) + "\n")
            sys.stdout.flush()
            n += 1
            time.sleep(1 / a.fps)
    except KeyboardInterrupt:
        pass


if __name__ == "__main__":
    main()
