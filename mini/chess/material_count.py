"""Material balance from a FEN string. Usage: python material_count.py ["FEN"]"""
import sys

VALUES = {"p": 1, "n": 3, "b": 3, "r": 5, "q": 9}
START = "rnbqkbnr/pppppppp/8/8/8/8/PPPPPPPP/RNBQKBNR w KQkq - 0 1"


def material(fen: str) -> tuple[int, int]:
    """Return (white, black) material in pawns (kings excluded)."""
    white = black = 0
    for ch in fen.split()[0]:
        v = VALUES.get(ch.lower())
        if v:
            if ch.isupper():
                white += v
            else:
                black += v
    return white, black


if __name__ == "__main__":
    fen = sys.argv[1] if len(sys.argv) > 1 else START
    w, b = material(fen)
    print(f"White {w}  Black {b}  balance {w - b:+d}")
