"""Reversi (Othello) self-play: greedy vs random, printing the win rate over many games."""
import random

DIRS = [(-1, -1), (-1, 0), (-1, 1), (0, -1), (0, 1), (1, -1), (1, 0), (1, 1)]


def new_board() -> list[list[int]]:
    b = [[0] * 8 for _ in range(8)]
    b[3][3] = b[4][4] = -1
    b[3][4] = b[4][3] = 1
    return b


def flips(b, r: int, c: int, me: int) -> list[tuple[int, int]]:
    """Discs flipped if `me` plays at (r, c); empty list means illegal."""
    if b[r][c]:
        return []
    out = []
    for dr, dc in DIRS:
        line, y, x = [], r + dr, c + dc
        while 0 <= y < 8 and 0 <= x < 8 and b[y][x] == -me:
            line.append((y, x))
            y, x = y + dr, x + dc
        if line and 0 <= y < 8 and 0 <= x < 8 and b[y][x] == me:
            out += line
    return out


def moves(b, me: int):
    return [((r, c), f) for r in range(8) for c in range(8) if (f := flips(b, r, c, me))]


def game(rng: random.Random, black_greedy: bool) -> int:
    """Return final disc difference from black's (1) view."""
    b, me, passes = new_board(), 1, 0
    while passes < 2:
        ms = moves(b, me)
        if not ms:
            passes += 1
        else:
            passes = 0
            greedy = (me == 1) == black_greedy
            (r, c), f = max(ms, key=lambda m: len(m[1])) if greedy else rng.choice(ms)
            b[r][c] = me
            for y, x in f:
                b[y][x] = me
        me = -me
    return sum(map(sum, b))


def main() -> None:
    rng = random.Random(3)
    n = 300
    for black_greedy in (True, False):
        wins = 0
        for _ in range(n):
            d = game(rng, black_greedy)
            wins += (d > 0) if black_greedy else (d < 0)
        print(f"greedy plays {'black' if black_greedy else 'white'}: greedy wins ~{100 * wins / n:.0f}% (draws excluded)")


if __name__ == "__main__":
    main()
