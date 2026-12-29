"""Halve a number rod by rod, the way an abacus user does: carry the remainder to the next rod."""


def halve_on_rods(rods: list[int]) -> tuple[list[int], int]:
    """rods: digits, most significant first. Return (quotient digits, remainder 0 or 1)."""
    out, carry = [], 0
    for d in rods:
        cur = carry * 10 + d
        out.append(cur // 2)
        carry = cur % 2
    return out, carry


if __name__ == "__main__":
    print(halve_on_rods([1, 2, 3, 5]))  # ([0, 6, 1, 7], 1)
