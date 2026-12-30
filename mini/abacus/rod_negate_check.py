"""Ten's-complement negatives on a fixed number of rods: encode, add, decode."""


def encode(n: int, rods: int) -> int:
    """Store n on `rods` rods; negatives become 10**rods - |n|."""
    lim = 10 ** rods
    if not -lim // 2 <= n < lim // 2:
        raise ValueError("number does not fit")
    return n % lim


def decode(v: int, rods: int) -> int:
    """Read rods back: values in the top half are negative."""
    lim = 10 ** rods
    return v - lim if v >= lim // 2 else v


def add(a: int, b: int, rods: int = 4) -> int:
    """Add on the abacus, dropping the carry off the leftmost rod."""
    return decode((encode(a, rods) + encode(b, rods)) % 10 ** rods, rods)


if __name__ == "__main__":
    assert encode(-1, 4) == 9999
    assert decode(9999, 4) == -1
    assert add(25, -40) == -15
    assert add(-7, 7) == 0
    for a, b in [(120, -30), (-499, 2), (300, 200)]:
        print(f"{a:5} + {b:5} = {add(a, b):5}  (rods {encode(a, 4):04d} + {encode(b, 4):04d})")
    print("ok")
