"""Coursing order: the cyclic order in which bells follow each other in the course."""


def coursing_order(row: tuple[int, ...]) -> list[int]:
    """Read a row's bells in the standard way: odd places then even places reversed.

    On an even number of bells, the coursing order of a row is the odd-place bells
    read forward followed by the even-place bells read backward (a cyclic sequence).
    """
    return list(row[0::2]) + list(row[1::2])[::-1]


def rotate_to(seq: list[int], first: int) -> list[int]:
    i = seq.index(first)
    return seq[i:] + seq[:i]


if __name__ == "__main__":
    for row in [(1, 2, 3, 4, 5, 6), (2, 4, 1, 3, 6, 5), (5, 3, 1, 2, 4, 6)]:
        print("".join(map(str, row)), "->", "".join(map(str, rotate_to(coursing_order(row), 6))))
