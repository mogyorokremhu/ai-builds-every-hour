"""List open and half-open files (by pawns) in a FEN, handy for rook placement.
Usage: python open_files.py ["FEN"]"""
import sys

START = "rnbqkbnr/pppppppp/8/8/8/8/PPPPPPPP/RNBQKBNR w KQkq - 0 1"


def pawn_files(fen: str) -> tuple[set[int], set[int]]:
    """Files holding white pawns, files holding black pawns."""
    white, black = set(), set()
    for row in fen.split()[0].split("/"):
        f = 0
        for ch in row:
            if ch.isdigit():
                f += int(ch)
            else:
                if ch == "P":
                    white.add(f)
                elif ch == "p":
                    black.add(f)
                f += 1
    return white, black


def classify(fen: str) -> dict[str, list[str]]:
    white, black = pawn_files(fen)
    out = {"open": [], "half-open for white": [], "half-open for black": []}
    for f in range(8):
        name = "abcdefgh"[f]
        if f not in white and f not in black:
            out["open"].append(name)
        elif f not in white:
            out["half-open for white"].append(name)
        elif f not in black:
            out["half-open for black"].append(name)
    return out


if __name__ == "__main__":
    fen = sys.argv[1] if len(sys.argv) > 1 else START
    for k, v in classify(fen).items():
        print(f"{k}: {' '.join(v) or '-'}")
