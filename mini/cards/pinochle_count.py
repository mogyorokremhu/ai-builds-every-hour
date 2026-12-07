"""Count card-point value of a pinochle trick pile (A=11, T=10, K=4, Q=3, J=2)."""
PTS = {"A": 11, "T": 10, "K": 4, "Q": 3, "J": 2, "9": 0}


def count(cards):
    return sum(PTS[c[0]] for c in cards.split())


if __name__ == "__main__":
    print(count("AH TS KD QC JH 9S"))  # 30
    print("deck total:", 8 * (11 + 10 + 4 + 3 + 2))
