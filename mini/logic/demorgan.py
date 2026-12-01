"""Verify De Morgan's laws (and generalisations to n variables) exhaustively."""
from itertools import product


def check_demorgan(n: int) -> bool:
    for bits in product([False, True], repeat=n):
        if (not all(bits)) != any(not b for b in bits):
            return False
        if (not any(bits)) != all(not b for b in bits):
            return False
    return True


if __name__ == "__main__":
    for n in range(1, 9):
        assert check_demorgan(n), n
        print(f"n={n}: NOT(AND)=OR(NOTs) and NOT(OR)=AND(NOTs) hold")
    print("ok")
