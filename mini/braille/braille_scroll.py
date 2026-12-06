"""Scrolling banner: a 5x7-ish blocky font rendered as braille, printed as frames."""
import sys

BITS = [[0x01, 0x08], [0x02, 0x10], [0x04, 0x20], [0x40, 0x80]]
FONT = {
    "A": ["010", "101", "111", "101", "101"], "B": ["110", "101", "110", "101", "110"],
    "C": ["011", "100", "100", "100", "011"], "D": ["110", "101", "101", "101", "110"],
    "E": ["111", "100", "110", "100", "111"], "H": ["101", "101", "111", "101", "101"],
    "I": ["111", "010", "010", "010", "111"], "L": ["100", "100", "100", "100", "111"],
    "O": ["010", "101", "101", "101", "010"], "R": ["110", "101", "110", "101", "101"],
    "S": ["011", "100", "010", "001", "110"], "T": ["111", "010", "010", "010", "010"],
    "W": ["101", "101", "101", "111", "101"], " ": ["000"] * 5,
}


def bitmap(text: str) -> list[list[int]]:
    """Concatenate glyphs (with 1-column gaps) into a 5-row bitmap, padded to 8 rows."""
    rows = [[] for _ in range(8)]
    for ch in text.upper():
        g = FONT.get(ch, FONT[" "])
        for r in range(8):
            rows[r] += [int(c) for c in g[r - 1]] + [0] if 1 <= r <= 5 else [0] * (len(g[0]) + 1)
    return rows


def frame(bm: list[list[int]], offset: int, width: int) -> str:
    """Return one two-row braille frame, ``width`` pixels wide, starting at offset."""
    total = len(bm[0])
    lines = []
    for cy in range(0, 8, 4):
        line = ""
        for cx in range(0, width, 2):
            code = 0
            for dy in range(4):
                for dx in range(2):
                    if bm[cy + dy][(offset + cx + dx) % total]:
                        code |= BITS[dy][dx]
            line += chr(0x2800 + code)
        lines.append(line)
    return "\n".join(lines)


if __name__ == "__main__":
    text = (sys.argv[1] if len(sys.argv) > 1 else "HELLO BRAILLE ") 
    bm = bitmap(text)
    for off in range(0, len(bm[0]), 6):
        print(frame(bm, off, 40))
        print()
