"""Print an ASCII guideline sheet: baseline, waist, ascender and descender lines."""
import sys


def ruling(x: float, asc: float, desc: float, lines: int, width: int = 40) -> str:
    """Rows are 1 per half nib width. Returns the sheet text."""
    out = []
    total = int((asc + x + desc) * 2)
    for n in range(lines):
        for r in range(total + 1):
            pos = r / 2
            if pos == 0:
                ch, tag = "-", " ascender"
            elif pos == asc:
                ch, tag = "=", " waist"
            elif pos == asc + x:
                ch, tag = "=", " baseline"
            elif pos == asc + x + desc:
                ch, tag = ".", " descender"
            else:
                continue
            out.append(ch * width + (tag if n == 0 else ""))
        out.append("")
    return "\n".join(out)


if __name__ == "__main__":
    n = int(sys.argv[1]) if len(sys.argv) > 1 else 2
    print(ruling(5, 3, 3, n))
