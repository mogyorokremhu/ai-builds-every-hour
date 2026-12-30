"""Round a number to a rod position (clear the lower rods, carry up if the next rod is 5 or more)."""


def round_to_rod(n: int, keep_rods_from_right: int) -> tuple[int, list[str]]:
    """Round non-negative n to a multiple of 10**keep_rods_from_right. Returns (result, log)."""
    if n < 0 or keep_rods_from_right < 0:
        raise ValueError("non-negative inputs only")
    unit = 10**keep_rods_from_right
    low, high = n % unit, n - n % unit
    log = [f"clear the lowest {keep_rods_from_right} rod(s): remainder {low}"]
    if low * 2 >= unit and unit > 1:
        high += unit
        log.append(f"remainder >= half: carry 1 onto rod {keep_rods_from_right}")
    else:
        log.append("remainder < half: leave the rod alone")
    return high, log


if __name__ == "__main__":
    assert round_to_rod(1234, 2)[0] == 1200
    assert round_to_rod(1250, 2)[0] == 1300
    assert round_to_rod(999, 1)[0] == 1000
    assert round_to_rod(57, 0)[0] == 57
    print(*round_to_rod(8765, 3)[1], sep="\n")
    print("ok")
