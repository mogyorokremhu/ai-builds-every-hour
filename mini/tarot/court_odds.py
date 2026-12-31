"""Exact odds of drawing at least one court card (Page, Knight, Queen, King) in an n-card hand. Usage: python court_odds.py [max_hand]"""
import sys
from math import comb


def at_least_one_court(hand: int, deck: int = 78, courts: int = 16) -> float:
    return 1 - comb(deck - courts, hand) / comb(deck, hand)


if __name__ == "__main__":
    top = int(sys.argv[1]) if len(sys.argv) > 1 else 10
    for n in range(1, top + 1):
        p = at_least_one_court(n)
        print(f"{n:2d} cards: {p:6.1%} {'*' * round(p * 40)}")
