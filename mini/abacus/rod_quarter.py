"""Quarter a number rod by rod (halve twice) with remainder tracking."""


def halve(digits: list[int]) -> tuple[list[int], int]:
    """Halve digits (most significant first); return (quotient digits, remainder 0/1)."""
    out, rem = [], 0
    for d in digits:
        cur = rem * 10 + d
        out.append(cur // 2)
        rem = cur % 2
    return out, rem


def quarter(n: int) -> tuple[int, int, list[str]]:
    digits = [int(c) for c in str(n)]
    log = []
    q1, r1 = halve(digits)
    log.append(f"first halve: {''.join(map(str, q1))} rem {r1}")
    q2, r2 = halve(q1)
    log.append(f"second halve: {''.join(map(str, q2))} rem {r2}")
    q = int("".join(map(str, q2)))
    return q, 2 * r2 + r1, log


if __name__ == "__main__":
    for n in (100, 123, 7, 9876):
        q, r, log = quarter(n)
        assert q == n // 4 and r == n % 4, (n, q, r)
        print(n, "->", q, "rem", r)
        print("  " + "; ".join(log))
    print("ok")
