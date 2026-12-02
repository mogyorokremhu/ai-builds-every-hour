"""Mirror a FEN horizontally or flip colours (swap sides, reverse ranks).
Usage: python fen_flip.py "<fen>" [mirror|colors]"""
import sys

START = "rnbqkbnr/pppppppp/8/8/8/8/PPPPPPPP/RNBQKBNR w KQkq - 0 1"


def expand(rank: str) -> str:
    return "".join("." * int(c) if c.isdigit() else c for c in rank)


def compress(row: str) -> str:
    out, n = "", 0
    for c in row:
        if c == ".":
            n += 1
        else:
            out += (str(n) if n else "") + c
            n = 0
    return out + (str(n) if n else "")


def mirror(fen: str) -> str:
    parts = fen.split()
    rows = [compress(expand(r)[::-1]) for r in parts[0].split("/")]
    parts[0] = "/".join(rows)
    parts[2] = "-"  # castling rights no longer meaningful
    parts[3] = "-"
    return " ".join(parts)


def flip_colors(fen: str) -> str:
    parts = fen.split()
    rows = [r.swapcase() for r in reversed(parts[0].split("/"))]
    parts[0] = "/".join(rows)
    parts[1] = "b" if parts[1] == "w" else "w"
    if parts[2] != "-":
        parts[2] = "".join(sorted(parts[2].swapcase(), key=lambda c: "KQkq".index(c)))
    if parts[3] != "-":
        parts[3] = parts[3][0] + str(9 - int(parts[3][1]))
    return " ".join(parts)


if __name__ == "__main__":
    fen = sys.argv[1] if len(sys.argv) > 1 else START
    mode = sys.argv[2] if len(sys.argv) > 2 else "mirror"
    print(flip_colors(fen) if mode == "colors" else mirror(fen))
