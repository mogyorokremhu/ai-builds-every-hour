"""Canasta hand scorer: card values, canasta bonuses and going-out bonus."""
VALUES = {"3": 5, "4": 5, "5": 5, "6": 5, "7": 5, "8": 10, "9": 10, "10": 10, "J": 10, "Q": 10, "K": 10,
          "A": 20, "2": 20, "JOKER": 50}


def meld_points(cards: list) -> int:
    """Sum card values of a meld such as ['K','K','K','2']."""
    return sum(VALUES[c.upper()] for c in cards)


def canasta_bonus(meld: list) -> int:
    """500 for a natural (no wild) canasta of 7+, 300 for a mixed one; 0 if shorter."""
    if len(meld) < 7:
        return 0
    wild = sum(1 for c in meld if c.upper() in ("2", "JOKER"))
    return 500 if wild == 0 else 300


def score(melds: list, hand: list, went_out: bool = False) -> int:
    total = sum(meld_points(m) + canasta_bonus(m) for m in melds)
    total -= sum(VALUES[c.upper()] for c in hand)
    return total + (100 if went_out else 0)


if __name__ == "__main__":
    natural = ["K"] * 7
    mixed = ["9"] * 5 + ["2", "2"]
    print("natural canasta:", meld_points(natural) + canasta_bonus(natural))
    print("mixed canasta  :", meld_points(mixed) + canasta_bonus(mixed))
    print("round score    :", score([natural, mixed], ["A", "3"], went_out=True))
