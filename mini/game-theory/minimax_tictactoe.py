"""Perfect-play tic-tac-toe by minimax with memoisation: proves the game value is a draw."""
from functools import lru_cache

LINES = [(0, 1, 2), (3, 4, 5), (6, 7, 8), (0, 3, 6), (1, 4, 7), (2, 5, 8), (0, 4, 8), (2, 4, 6)]


def winner(b: str) -> str:
    for i, j, k in LINES:
        if b[i] != "." and b[i] == b[j] == b[k]:
            return b[i]
    return ""


@lru_cache(maxsize=None)
def value(b: str, turn: str) -> int:
    """+1 if X wins with best play, -1 if O wins, 0 draw."""
    w = winner(b)
    if w:
        return 1 if w == "X" else -1
    if "." not in b:
        return 0
    nxt = "O" if turn == "X" else "X"
    vals = [value(b[:i] + turn + b[i + 1:], nxt) for i, ch in enumerate(b) if ch == "."]
    return max(vals) if turn == "X" else min(vals)


def best_move(b: str, turn: str) -> int:
    nxt = "O" if turn == "X" else "X"
    moves = [(value(b[:i] + turn + b[i + 1:], nxt), i) for i, ch in enumerate(b) if ch == "."]
    return (max if turn == "X" else min)(moves)[1]


def main() -> None:
    print("Game value from empty board:", value("." * 9, "X"), "(0 = draw)")
    print("States evaluated:", value.cache_info().currsize)
    b, turn = "." * 9, "X"
    while not winner(b) and "." in b:
        i = best_move(b, turn)
        b = b[:i] + turn + b[i + 1:]
        turn = "O" if turn == "X" else "X"
    for r in range(3):
        print(" ".join(b[3 * r:3 * r + 3]))
    print("Result:", winner(b) or "draw")


if __name__ == "__main__":
    main()
