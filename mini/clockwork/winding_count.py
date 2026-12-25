"""How many crown turns to fully wind a barrel, given gear ratio and barrel turns."""
from fractions import Fraction


def crown_turns(barrel_turns: int, ratio_num: int, ratio_den: int) -> Fraction:
    """Crown turns needed when crown:barrel ratio is ratio_num:ratio_den."""
    if min(barrel_turns, ratio_num, ratio_den) <= 0:
        raise ValueError("all arguments must be positive")
    return Fraction(barrel_turns * ratio_num, ratio_den)


if __name__ == "__main__":
    print(crown_turns(7, 12, 1), "crown turns for 7 barrel turns at 12:1")
    print(crown_turns(5, 7, 2), "crown turns at 7:2")
