"""Describe the castling-rights field of a FEN string.

Usage: python castling_rights.py "rnbqkbnr/pppppppp/8/8/8/8/PPPPPPPP/RNBQKBNR w KQkq - 0 1"
"""
import sys

NAMES = {"K": "White kingside", "Q": "White queenside", "k": "Black kingside", "q": "Black queenside"}


def rights(fen: str) -> list[str]:
    """Return human-readable castling rights (empty if none)."""
    field = fen.split()[2] if len(fen.split()) > 2 else "-"
    return [NAMES[c] for c in field if c in NAMES]


def validate(fen: str) -> list[str]:
    """Flag rights that contradict the piece placement (king or rook moved off its square)."""
    rows = fen.split()[0].split("/")
    board = []
    for row in rows:
        line = ""
        for ch in row:
            line += "." * int(ch) if ch.isdigit() else ch
        board.append(line)
    field = fen.split()[2] if len(fen.split()) > 2 else "-"
    need = {"K": (7, 4, "K", 7, 7), "Q": (7, 4, "K", 7, 0), "k": (0, 4, "k", 0, 7), "q": (0, 4, "k", 0, 0)}
    problems = []
    for c in field:
        if c not in need:
            continue
        kr, kc, king, rr, rc = need[c]
        rook = "R" if c.isupper() else "r"
        if board[kr][kc] != king:
            problems.append(f"{c}: king not on its home square")
        if board[rr][rc] != rook:
            problems.append(f"{c}: rook not on its home square")
    return problems


if __name__ == "__main__":
    f = sys.argv[1] if len(sys.argv) > 1 else "rnbqkbnr/pppppppp/8/8/8/8/PPPPPPPP/RNBQKBNR w KQkq - 0 1"
    print("Rights:", ", ".join(rights(f)) or "none")
    print("Problems:", "; ".join(validate(f)) or "none")
