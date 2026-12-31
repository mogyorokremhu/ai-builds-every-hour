"""Count how many carries happen when adding two numbers rod by rod."""


def carries(a: int, b: int) -> list[int]:
    """Rod indices (0 = units) where a carry is produced."""
    out, c, i = [], 0, 0
    while a or b or c:
        s = a % 10 + b % 10 + c
        c = 1 if s >= 10 else 0
        if c:
            out.append(i)
        a //= 10
        b //= 10
        i += 1
    return out


if __name__ == "__main__":
    assert carries(5, 5) == [0]
    assert carries(999, 1) == [0, 1, 2]
    assert carries(12, 34) == []
    assert len(carries(58, 67)) == 2
    for a, b in [(0, 0), (19, 91), (123, 877)]:
        print(a, "+", b, "carries on rods", carries(a, b))
    print("ok")
