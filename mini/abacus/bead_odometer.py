"""Count the total bead moves needed to count upward from 0 to N on one rod set."""


def beads(d: int) -> tuple[int, int]:
    """(heaven, earth) beads against the bar for digit d."""
    return (1 if d >= 5 else 0, d % 5)


def move_cost(a: int, b: int, rods: int) -> int:
    ca, cb = str(a).zfill(rods), str(b).zfill(rods)
    total = 0
    for x, y in zip(ca, cb):
        hx, ex = beads(int(x))
        hy, ey = beads(int(y))
        total += abs(hx - hy) + abs(ex - ey)
    return total


def count_up_cost(n: int, rods: int = 4) -> int:
    return sum(move_cost(i, i + 1, rods) for i in range(n))


if __name__ == "__main__":
    assert move_cost(0, 1, 3) == 1
    assert move_cost(4, 5, 3) == 5  # 4 earth down, 1 heaven up: 4+1
    for n in (9, 10, 99, 1000):
        print(n, count_up_cost(n, 4))
    assert count_up_cost(1, 2) == 1
    print("ok")
