"""Convert between algebraic squares and indices, and report colour and distance.
Usage: python square_tools.py e4 [g8]"""
import sys


def to_index(sq: str) -> tuple[int, int]:
    """'e4' -> (file 4, rank 3), zero-based."""
    if len(sq) != 2 or sq[0] not in "abcdefgh" or sq[1] not in "12345678":
        raise ValueError(f"bad square {sq!r}")
    return ord(sq[0]) - 97, int(sq[1]) - 1


def to_name(f: int, r: int) -> str:
    return "abcdefgh"[f] + str(r + 1)


def color(sq: str) -> str:
    f, r = to_index(sq)
    return "dark" if (f + r) % 2 == 0 else "light"


def king_distance(a: str, b: str) -> int:
    (f1, r1), (f2, r2) = to_index(a), to_index(b)
    return max(abs(f1 - f2), abs(r1 - r2))


def knight_distance(a: str, b: str) -> int:
    """Minimum knight moves between squares (BFS)."""
    start, goal = to_index(a), to_index(b)
    seen, frontier, d = {start}, [start], 0
    while frontier:
        if goal in frontier:
            return d
        nxt = []
        for f, r in frontier:
            for df, dr in ((1, 2), (2, 1), (-1, 2), (-2, 1), (1, -2), (2, -1), (-1, -2), (-2, -1)):
                p = (f + df, r + dr)
                if 0 <= p[0] < 8 and 0 <= p[1] < 8 and p not in seen:
                    seen.add(p)
                    nxt.append(p)
        frontier, d = nxt, d + 1
    return -1


if __name__ == "__main__":
    a = sys.argv[1] if len(sys.argv) > 1 else "e4"
    print(f"{a}: index {to_index(a)}, {color(a)} square")
    if len(sys.argv) > 2:
        b = sys.argv[2]
        print(f"king distance {king_distance(a, b)}, knight distance {knight_distance(a, b)}")
