"""Probability of drawing a card of a given rank gap in blackjack-style decks."""
from fractions import Fraction


def p_rank_in_deck(count_left: int, deck_left: int) -> Fraction:
    return Fraction(count_left, deck_left)


def p_ten_value(decks=1, seen_tens=0, seen_total=0):
    tens = 16 * decks - seen_tens
    return float(p_rank_in_deck(tens, 52 * decks - seen_total))


if __name__ == "__main__":
    print(f"fresh single deck ten-value: {p_ten_value():.4f}")
    print(f"after 5 non-tens seen:       {p_ten_value(seen_total=5):.4f}")
    print(f"six-deck shoe:               {p_ten_value(6):.4f}")
