"""Detect the bishop pair and bishop colour complexes from a FEN string."""
import sys

def parse_board(fen: str) -> list[list[str]]:
    rows = fen.split()[0].split("/")
    board = []
    for r in rows:
        line: list[str] = []
        for ch in r:
            line.extend("." * int(ch)) if ch.isdigit() else line.append(ch)
        board.append(line)
    return board

def bishops(fen: str) -> dict[str, list[str]]:
    """Return {'white': [squares], 'black': [squares]} of bishop positions."""
    out = {"white": [], "black": []}
    for r, row in enumerate(parse_board(fen)):
        for c, p in enumerate(row):
            if p in "Bb":
                out["white" if p == "B" else "black"].append("abcdefgh"[c] + str(8 - r))
    return out

def square_colour(sq: str) -> str:
    return "dark" if ("abcdefgh".index(sq[0]) + int(sq[1])) % 2 == 1 else "light"

def report(fen: str) -> str:
    lines = []
    for side, sqs in bishops(fen).items():
        cols = sorted(square_colour(s) for s in sqs)
        pair = len(set(cols)) == 2
        lines.append(f"{side}: {', '.join(sqs) or '-'} ({'bishop pair' if pair else ', '.join(cols) or 'none'})")
    return "\n".join(lines)

if __name__ == "__main__":
    fen = " ".join(sys.argv[1:]) or "rnbqkbnr/pppppppp/8/8/8/8/PPPPPPPP/RNBQKBNR w KQkq - 0 1"
    print(report(fen))
