"""Convert a FEN's counters to a ply number and describe the game phase roughly."""
import sys


def ply(fen: str) -> int:
    """Plies played before this position (white to move at move 1 = ply 0)."""
    parts = fen.split()
    side, move = parts[1], int(parts[5])
    return (move - 1) * 2 + (1 if side == "b" else 0)


def phase(fen: str) -> str:
    """Opening / middlegame / endgame from non-pawn material left on the board."""
    weights = {"n": 3, "b": 3, "r": 5, "q": 9}
    total = sum(weights.get(ch.lower(), 0) for ch in fen.split()[0])
    return "endgame" if total <= 26 else "middlegame" if total <= 50 else "opening"


if __name__ == "__main__":
    f = sys.argv[1] if len(sys.argv) > 1 else "rnbqkbnr/pppppppp/8/8/4P3/8/PPPP1PPP/RNBQKBNR b KQkq e3 0 1"
    print(f"ply {ply(f)}, phase: {phase(f)}")
