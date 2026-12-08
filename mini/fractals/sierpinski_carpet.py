"""Sierpinski carpet printed with recursion-free digit tests: (x, y) is a hole if some base-3 digit pair is (1, 1)."""


def in_carpet(x: int, y: int) -> bool:
    while x or y:
        if x % 3 == 1 and y % 3 == 1:
            return False
        x //= 3
        y //= 3
    return True


def carpet(order: int) -> list[str]:
    n = 3 ** order
    return ["".join("#" if in_carpet(x, y) else " " for x in range(n)) for y in range(n)]


if __name__ == "__main__":
    print("\n".join(carpet(3)))
    n = 3 ** 4
    filled = sum(in_carpet(x, y) for x in range(n) for y in range(n))
    assert filled == 8 ** 4  # each step keeps 8 of 9 squares
    print(f"order 4: {filled} of {n * n} cells filled (8^4)")
