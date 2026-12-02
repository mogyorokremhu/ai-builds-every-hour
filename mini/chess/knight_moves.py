"""Show how many moves a knight has from each square on an empty board.
Usage: python knight_moves.py [square]"""
import sys

DELTAS = [(1, 2), (2, 1), (-1, 2), (-2, 1), (1, -2), (2, -1), (-1, -2), (-2, -1)]


def moves(f: int, r: int) -> list[tuple[int, int]]:
    return [(f + df, r + dr) for df, dr in DELTAS if 0 <= f + df < 8 and 0 <= r + dr < 8]


def name(f: int, r: int) -> str:
    return "abcdefgh"[f] + str(r + 1)


def main() -> None:
    if len(sys.argv) > 1:
        sq = sys.argv[1]
        f, r = ord(sq[0]) - 97, int(sq[1]) - 1
        print(sq, "->", " ".join(name(*m) for m in moves(f, r)))
        return
    for r in range(7, -1, -1):
        print(r + 1, " ".join(str(len(moves(f, r))) for f in range(8)))
    print("  a b c d e f g h")


if __name__ == "__main__":
    main()
