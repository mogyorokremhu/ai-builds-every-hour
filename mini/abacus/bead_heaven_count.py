"""Count heaven beads (the 5s) lit across all rods of a number."""


def heaven_beads(n: int) -> int:
    return sum(1 for c in str(abs(n)) if int(c) >= 5)


def earth_beads(n: int) -> int:
    return sum(int(c) % 5 for c in str(abs(n)))


if __name__ == "__main__":
    for n in (0, 5, 1234, 98765):
        print(n, heaven_beads(n), earth_beads(n))
    assert heaven_beads(98765) == 5
    assert earth_beads(98765) == 10
    assert heaven_beads(1234) == 0 and earth_beads(1234) == 10
    assert heaven_beads(0) == 0
    print("ok")
