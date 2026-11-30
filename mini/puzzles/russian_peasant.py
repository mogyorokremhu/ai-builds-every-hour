"""Russian peasant multiplication: halve one number, double the other, add odd rows."""


def peasant(a: int, b: int, trace: bool = False) -> int:
    total = 0
    while a > 0:
        if a % 2 == 1:
            total += b
        if trace:
            print(f"{a:6d} {b:8d} {'*' if a % 2 else ''}")
        a //= 2
        b *= 2
    return total


if __name__ == "__main__":
    print(peasant(37, 41, trace=True))
    for x, y in [(0, 5), (1, 1), (13, 17), (255, 255)]:
        assert peasant(x, y) == x * y
    print("ok")
