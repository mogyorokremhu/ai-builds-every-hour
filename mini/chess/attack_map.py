"""Show how many pieces attack each square (knights, kings, pawns, sliders).
Usage: python attack_map.py ["FEN"]"""
import sys

START = "rnbqkbnr/pppppppp/8/8/8/8/PPPPPPPP/RNBQKBNR w KQkq - 0 1"
KNIGHT = [(1, 2), (2, 1), (-1, 2), (-2, 1), (1, -2), (2, -1), (-1, -2), (-2, -1)]
ORTHO = [(1, 0), (-1, 0), (0, 1), (0, -1)]
DIAG = [(1, 1), (1, -1), (-1, 1), (-1, -1)]


def board(fen: str) -> dict[tuple[int, int], str]:
    """Map (rank_index 0=rank8, file) -> piece letter."""
    out = {}
    for r, row in enumerate(fen.split()[0].split("/")):
        f = 0
        for ch in row:
            if ch.isdigit():
                f += int(ch)
            else:
                out[(r, f)] = ch
                f += 1
    return out


def attacks(fen: str, white: bool) -> list[list[int]]:
    """8x8 counts of attacks by the chosen side."""
    b = board(fen)
    grid = [[0] * 8 for _ in range(8)]

    def mark(r: int, f: int) -> None:
        if 0 <= r < 8 and 0 <= f < 8:
            grid[r][f] += 1

    for (r, f), ch in b.items():
        if ch.isupper() != white:
            continue
        k = ch.lower()
        if k == "p":
            d = -1 if white else 1
            mark(r + d, f - 1)
            mark(r + d, f + 1)
        elif k == "n":
            for dr, df in KNIGHT:
                mark(r + dr, f + df)
        elif k == "k":
            for dr, df in ORTHO + DIAG:
                mark(r + dr, f + df)
        else:
            dirs = (ORTHO if k == "r" else DIAG if k == "b" else ORTHO + DIAG)
            for dr, df in dirs:
                rr, ff = r + dr, f + df
                while 0 <= rr < 8 and 0 <= ff < 8:
                    mark(rr, ff)
                    if (rr, ff) in b:
                        break
                    rr, ff = rr + dr, ff + df
    return grid


if __name__ == "__main__":
    fen = sys.argv[1] if len(sys.argv) > 1 else START
    for side, w in (("White", True), ("Black", False)):
        print(f"{side} attacks:")
        for i, row in enumerate(attacks(fen, w)):
            print(f"{8 - i} " + " ".join(str(n) if n else "." for n in row))
        print("  a b c d e f g h")
