"""Print the current (or given) time as large braille-dot digits."""
import sys
import time

# 3x5 dot font for digits and colon, rendered into 2x4 braille cells.
FONT = {
    "0": ["111", "101", "101", "101", "111"], "1": ["010", "110", "010", "010", "111"],
    "2": ["111", "001", "111", "100", "111"], "3": ["111", "001", "111", "001", "111"],
    "4": ["101", "101", "111", "001", "001"], "5": ["111", "100", "111", "001", "111"],
    "6": ["111", "100", "111", "101", "111"], "7": ["111", "001", "010", "010", "010"],
    "8": ["111", "101", "111", "101", "111"], "9": ["111", "101", "111", "001", "111"],
    ":": ["0", "1", "0", "1", "0"],
}
BITS = {(0, 0): 0, (0, 1): 1, (0, 2): 2, (1, 0): 3, (1, 1): 4, (1, 2): 5, (0, 3): 6, (1, 3): 7}


def render(text: str) -> str:
    """Render text like '12:34' as two rows of braille cells."""
    cols = []
    for ch in text:
        glyph = FONT[ch]
        for x in range(len(glyph[0])):
            cols.append([glyph[y][x] == "1" for y in range(5)] + [False] * 3)
        cols.append([False] * 8)
    if len(cols) % 2:
        cols.append([False] * 8)
    lines = []
    for row in range(2):
        line = ""
        for c in range(0, len(cols), 2):
            v = 0
            for (dx, dy), bit in BITS.items():
                if cols[c + dx][row * 4 + dy]:
                    v |= 1 << bit
            line += chr(0x2800 + v)
        lines.append(line)
    return "\n".join(lines)


if __name__ == "__main__":
    t = sys.argv[1] if len(sys.argv) > 1 else time.strftime("%H:%M:%S")
    print(render(t))
