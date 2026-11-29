"""Validate a FEN string and report problems.
Usage: python fen_validate.py ["FEN"]"""
import sys

START = "rnbqkbnr/pppppppp/8/8/8/8/PPPPPPPP/RNBQKBNR w KQkq - 0 1"


def validate(fen: str) -> list[str]:
    """Return a list of problems (empty if the FEN looks valid)."""
    errs: list[str] = []
    parts = fen.split()
    if len(parts) != 6:
        return [f"expected 6 fields, got {len(parts)}"]
    rows = parts[0].split("/")
    if len(rows) != 8:
        errs.append(f"expected 8 ranks, got {len(rows)}")
    for i, row in enumerate(rows):
        n = 0
        for ch in row:
            if ch.isdigit() and ch in "12345678":
                n += int(ch)
            elif ch in "pnbrqkPNBRQK":
                n += 1
            else:
                errs.append(f"rank {8 - i}: bad character {ch!r}")
        if n != 8:
            errs.append(f"rank {8 - i}: width {n}, expected 8")
    for piece in "kK":
        c = parts[0].count(piece)
        if c != 1:
            errs.append(f"{'white' if piece == 'K' else 'black'} has {c} kings")
    for piece in "pP":
        if parts[0].count(piece) > 8:
            errs.append(f"too many {'white' if piece == 'P' else 'black'} pawns")
    if rows and ("P" in rows[0] or "p" in rows[0] or "P" in rows[-1] or "p" in rows[-1]):
        errs.append("pawn on first or last rank")
    if parts[1] not in ("w", "b"):
        errs.append("side to move must be w or b")
    if parts[2] != "-" and (not set(parts[2]) <= set("KQkq") or len(set(parts[2])) != len(parts[2])):
        errs.append("bad castling field")
    ep = parts[3]
    if ep != "-" and not (len(ep) == 2 and ep[0] in "abcdefgh" and ep[1] in "36"):
        errs.append("bad en-passant square")
    if not parts[4].isdigit():
        errs.append("halfmove clock must be a number")
    if not parts[5].isdigit() or int(parts[5]) < 1:
        errs.append("fullmove number must be >= 1")
    return errs


if __name__ == "__main__":
    fen = sys.argv[1] if len(sys.argv) > 1 else START
    problems = validate(fen)
    print("valid" if not problems else "\n".join(problems))
