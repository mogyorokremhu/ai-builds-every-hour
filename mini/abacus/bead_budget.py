"""How many rods does a sum need? Track the widest running value of a calculation."""


def rods_needed(n: int) -> int:
    return max(1, len(str(abs(n))))


def budget(start: int, ops: list[tuple[str, int]]) -> tuple[int, list[tuple[str, int, int]]]:
    """Apply ('+'|'-'|'*', value) operations; return the peak rod count and a trace."""
    value, peak, trace = start, rods_needed(start), []
    for op, v in ops:
        value = value + v if op == "+" else value - v if op == "-" else value * v
        peak = max(peak, rods_needed(value))
        trace.append((f"{op}{v}", value, rods_needed(value)))
    return peak, trace


if __name__ == "__main__":
    peak, trace = budget(95, [("+", 10), ("*", 12), ("-", 1000), ("*", 99)])
    for step, val, rods in trace:
        print(f"{step:>6} -> {val:>8} ({rods} rods)")
    print("rods to reserve:", peak)
    assert budget(9, [("+", 1)])[0] == 2
    assert rods_needed(0) == 1
    print("ok")
