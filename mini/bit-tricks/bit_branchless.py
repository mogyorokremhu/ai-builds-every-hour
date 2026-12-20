"""Branchless min/max/abs/sign/select tricks on fixed-width signed ints."""
W = 32
MASK = (1 << W) - 1


def s(x: int) -> int:
    """Interpret the low W bits as signed."""
    x &= MASK
    return x - (1 << W) if x >> (W - 1) else x


def bmin(a: int, b: int) -> int:
    return s(b ^ ((a ^ b) & -int(a < b)))


def bmax(a: int, b: int) -> int:
    return s(a ^ ((a ^ b) & -int(a < b)))


def select(cond: int, a: int, b: int) -> int:
    """a if cond else b, with no branch on cond."""
    m = -int(bool(cond)) & MASK
    return s((a & m) | (b & ~m))


def sgn(x: int) -> int:
    return int(x > 0) - int(x < 0)


if __name__ == "__main__":
    import random
    for _ in range(2000):
        a, b = random.randint(-2**31, 2**31 - 1), random.randint(-2**31, 2**31 - 1)
        assert bmin(a, b) == min(a, b) and bmax(a, b) == max(a, b)
        assert select(1, a, b) == a and select(0, a, b) == b
    print("min/max/select verified on 2000 random pairs; sgn(-9) =", sgn(-9))
