"""Crazy Eights simulation: how long does a 2-player game take?

Players play any legal card (matching suit or rank, eights are wild and pick their
most-held suit). Reports mean game length and first-player win rate.
"""
import random
from statistics import mean

SUITS = "SHDC"
RANKS = list(range(1, 14))


def play_game(rng: random.Random) -> tuple[int, int]:
    deck = [(r, s) for r in RANKS for s in SUITS]
    rng.shuffle(deck)
    hands = [[deck.pop() for _ in range(7)] for _ in range(2)]
    top = deck.pop()
    suit = top[1]
    turn = 0
    for rounds in range(1, 2000):
        hand = hands[turn]
        legal = [c for c in hand if c[0] == 8 or c[1] == suit or c[0] == top[0]]
        if not legal:
            if deck:
                hand.append(deck.pop())
                continue
            turn ^= 1
            continue
        card = min(legal, key=lambda c: c[0] == 8)
        hand.remove(card)
        top = card
        suit = card[1]
        if card[0] == 8 and hand:
            suit = max(SUITS, key=lambda s: sum(c[1] == s for c in hand))
        if not hand:
            return turn, rounds
        turn ^= 1
    return -1, 2000


def main(n: int = 5000, seed: int = 3) -> None:
    rng = random.Random(seed)
    res = [play_game(rng) for _ in range(n)]
    done = [r for r in res if r[0] >= 0]
    print(f"games finished: {len(done)}/{n}")
    print(f"mean turns: {mean(r[1] for r in done):.1f}")
    print(f"first player wins: {sum(r[0] == 0 for r in done) / len(done):.1%}")


if __name__ == "__main__":
    main()
