"""Digital roots: repeated digit sum, additive persistence, and the mod-9 shortcut."""


def digital_root(n: int) -> int:
    while n >= 10:
        n = sum(int(d) for d in str(n))
    return n


def persistence(n: int) -> int:
    steps = 0
    while n >= 10:
        n = sum(int(d) for d in str(n))
        steps += 1
    return steps


def shortcut(n: int) -> int:
    return 0 if n == 0 else 1 + (n - 1) % 9


if __name__ == "__main__":
    for n in [0, 9, 38, 493193, 999999999999]:
        assert digital_root(n) == shortcut(n)
        print(n, digital_root(n), persistence(n))
    print("ok")
