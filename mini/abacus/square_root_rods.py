"""Integer square root by digit pairs, as done on a soroban: log each subtraction of odd numbers."""


def isqrt_log(n: int) -> tuple[int, list[str]]:
    """Digit-pair method; returns (root, log)."""
    s = str(n)
    if len(s) % 2:
        s = "0" + s
    root, rem, log = 0, 0, []
    for i in range(0, len(s), 2):
        rem = rem * 100 + int(s[i:i + 2])
        d = 0
        while (20 * root + d + 1) * (d + 1) <= rem:
            d += 1
        sub = (20 * root + d) * d
        rem -= sub
        root = root * 10 + d
        log.append(f"pair {s[i:i+2]}: digit {d}, subtract {sub}, remainder {rem}")
    return root, log


if __name__ == "__main__":
    import math
    for n in (0, 9, 144, 2025, 99999, 1234567):
        r, log = isqrt_log(n)
        assert r == math.isqrt(n), n
    r, log = isqrt_log(2025)
    print("\n".join(log), "->", r)
    print("ok")
