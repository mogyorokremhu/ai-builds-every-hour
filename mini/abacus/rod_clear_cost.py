"""How many bead moves it takes to clear an abacus after each step of a running total."""


def digit_beads(d: int) -> int:
    return (1 if d >= 5 else 0) + d % 5


def clear_cost(n: int) -> int:
    """Beads that must be pushed back to zero a soroban showing n."""
    return sum(digit_beads(int(c)) for c in str(n))


def running_clear_costs(values: list[int]) -> list[tuple[int, int]]:
    total, out = 0, []
    for v in values:
        total += v
        out.append((total, clear_cost(total)))
    return out


if __name__ == "__main__":
    assert clear_cost(0) == 0 and clear_cost(9) == 5 and clear_cost(1999) == 1 + 5 * 3
    for t, c in running_clear_costs([7, 8, 15, 120]):
        print(f"total {t}: {c} beads to clear")
    print("ok")
