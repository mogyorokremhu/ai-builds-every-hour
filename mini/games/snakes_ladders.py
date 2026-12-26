"""Snakes and Ladders: Monte-Carlo average game length and first-player advantage."""
import random

JUMPS = {1: 38, 4: 14, 9: 31, 21: 42, 28: 84, 36: 44, 51: 67, 71: 91, 80: 100,
         16: 6, 47: 26, 49: 11, 56: 53, 62: 19, 64: 60, 87: 24, 93: 73, 95: 75, 98: 78}


def play(players: int, rng: random.Random) -> tuple[int, int]:
    """Return (winner index, total turns). Exact roll to 100 is not required; overshoot stays put."""
    pos = [0] * players
    turn = 0
    while True:
        for p in range(players):
            turn += 1
            nxt = pos[p] + rng.randint(1, 6)
            if nxt <= 100:
                pos[p] = JUMPS.get(nxt, nxt)
            if pos[p] == 100:
                return p, turn


def main() -> None:
    rng = random.Random(7)
    games = 20000
    for players in (1, 2, 4):
        wins = [0] * players
        total = 0
        for _ in range(games):
            w, t = play(players, rng)
            wins[w] += 1
            total += t
        share = ", ".join(f"{100 * x / games:.1f}%" for x in wins)
        print(f"{players} players: avg {total / games:.1f} turns total; win share {share}")


if __name__ == "__main__":
    main()
