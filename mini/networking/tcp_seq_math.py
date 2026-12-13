"""TCP sequence-number arithmetic with 32-bit wraparound (RFC 1982 style serial comparison).

Usage: python tcp_seq_math.py   (demo + self-check)
"""
MOD = 1 << 32


def seq_add(a: int, n: int) -> int:
    return (a + n) % MOD


def seq_lt(a: int, b: int) -> bool:
    """True if a comes before b, even across the wrap point."""
    return a != b and ((b - a) % MOD) < MOD // 2


def in_window(seq: int, left: int, size: int) -> bool:
    return (seq - left) % MOD < size


def segments_to_ack(isn: int, lengths: list[int]) -> list[int]:
    """Cumulative ACK number after each in-order segment."""
    acks, cur = [], isn
    for n in lengths:
        cur = seq_add(cur, n)
        acks.append(cur)
    return acks


if __name__ == "__main__":
    assert seq_add(MOD - 10, 20) == 10
    assert seq_lt(MOD - 5, 3) and not seq_lt(3, MOD - 5)
    assert in_window(2, MOD - 4, 10) and not in_window(8, MOD - 4, 10)
    assert segments_to_ack(MOD - 100, [60, 60, 60]) == [MOD - 40, 20, 80]
    print("tcp seq math: ok")
