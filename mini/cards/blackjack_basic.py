"""Blackjack: compare simple strategies by simulation. Run: python blackjack_basic.py"""
import random


def total(hand: list[int]) -> tuple[int, bool]:
    s = sum(hand)
    aces = hand.count(11)
    while s > 21 and aces:
        s -= 10
        aces -= 1
    return s, aces > 0


def draw(rng: random.Random) -> int:
    r = rng.randint(1, 13)
    return 11 if r == 1 else min(r, 10)


def play(rng: random.Random, stand_on: int, use_dealer_card: bool) -> int:
    """Return +1 win, 0 push, -1 loss (no splits/doubles; natural pays 1)."""
    player, dealer = [draw(rng), draw(rng)], [draw(rng), draw(rng)]
    if total(player)[0] == 21:
        return 0 if total(dealer)[0] == 21 else 1
    up = dealer[0]
    limit = stand_on
    if use_dealer_card:
        limit = 12 if 2 <= up <= 6 else 17
    while True:
        s, soft = total(player)
        if s >= limit and not (soft and s == 17 and limit >= 17):
            break
        player.append(draw(rng))
        if total(player)[0] > 21:
            return -1
    while total(dealer)[0] < 17:
        dealer.append(draw(rng))
    p, d = total(player)[0], total(dealer)[0]
    return 1 if d > 21 or p > d else (0 if p == d else -1)


def main() -> None:
    n = 100000
    for label, stand, use in [("stand on 15", 15, False), ("stand on 17", 17, False),
                              ("mimic the dealer (17)", 17, False), ("basic: 12 vs 2-6, else 17", 0, True)]:
        rng = random.Random(3)
        net = sum(play(rng, stand, use) for _ in range(n))
        print(f"{label:<28} edge per hand: {net / n:+.3f}")


if __name__ == "__main__":
    main()
