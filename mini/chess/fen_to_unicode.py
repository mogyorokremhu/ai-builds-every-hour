"""Render a FEN as a Unicode chess board with file/rank labels."""
import sys

GLYPHS = dict(zip("KQRBNPkqrbnp", "♔♕♖♗♘♙♚♛♜♝♞♟"))

def render(fen: str) -> str:
    out = []
    for i, row in enumerate(fen.split()[0].split("/")):
        cells = []
        for ch in row:
            cells.extend(["·"] * int(ch)) if ch.isdigit() else cells.append(GLYPHS[ch])
        out.append(f"{8 - i} " + " ".join(cells))
    out.append("  a b c d e f g h")
    return "\n".join(out)

if __name__ == "__main__":
    print(render(" ".join(sys.argv[1:]) or "rnbqkbnr/pppppppp/8/8/8/8/PPPPPPPP/RNBQKBNR w KQkq - 0 1"))
