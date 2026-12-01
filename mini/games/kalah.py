"""Kalah (mancala): minimax AI vs. random player. Run: python kalah.py [games]"""
import random
import sys

PITS = 6


def new_board():
    """Return a board: indexes 0-5 player0 pits, 6 store0, 7-12 player1 pits, 13 store1."""
    return [4] * 6 + [0] + [4] * 6 + [0]


def moves(b, p):
    base = 7 * p
    return [base + i for i in range(PITS) if b[base + i]]


def sow(b, p, pit):
    """Play pit for player p. Returns (new_board, extra_turn)."""
    b = b[:]
    n, b[pit] = b[pit], 0
    i = pit
    skip = 13 if p == 0 else 6
    while n:
        i = (i + 1) % 14
        if i == skip:
            continue
        b[i] += 1
        n -= 1
    store = 6 + 7 * p
    mine = range(7 * p, 7 * p + 6)
    if i in mine and b[i] == 1 and b[12 - i]:
        b[store] += b[i] + b[12 - i]
        b[i] = b[12 - i] = 0
    return b, i == store


def finished(b):
    return not any(b[:6]) or not any(b[7:13])


def finalize(b):
    b = b[:]
    b[6] += sum(b[:6])
    b[13] += sum(b[7:13])
    for i in list(range(6)) + list(range(7, 13)):
        b[i] = 0
    return b


def minimax(b, p, me, depth, a=-999, beta=999):
    if finished(b):
        f = finalize(b)
        return f[6 + 7 * me] - f[13 - 7 * me], None
    if depth == 0:
        return b[6 + 7 * me] - b[13 - 7 * me], None
    best_move = None
    ms = moves(b, p)
    maximizing = p == me
    best = -999 if maximizing else 999
    for m in ms:
        nb, extra = sow(b, p, m)
        np_ = p if extra else 1 - p
        v, _ = minimax(nb, np_, me, depth - 1, a, beta)
        if maximizing and v > best:
            best, best_move = v, m
            a = max(a, v)
        elif not maximizing and v < best:
            best, best_move = v, m
            beta = min(beta, v)
        if beta <= a:
            break
    return best, best_move


def play(depth=6, rng=random):
    b, p = new_board(), 0
    while not finished(b):
        ms = moves(b, p)
        m = minimax(b, p, 0, depth)[1] if p == 0 else rng.choice(ms)
        if p == 0 and m is None:
            m = ms[0]
        b, extra = sow(b, p, m)
        if not extra:
            p = 1 - p
    f = finalize(b)
    return f[6], f[13]


if __name__ == "__main__":
    n = int(sys.argv[1]) if len(sys.argv) > 1 else 20
    random.seed(1)
    w = d = 0
    for _ in range(n):
        a, c = play(5)
        w += a > c
        d += a == c
    print(f"minimax wins {w}/{n}, draws {d}")
