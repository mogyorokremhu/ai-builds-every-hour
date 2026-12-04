"""Plain Bob Minimus on 4 bells via place notation: a true extent of 24 rows."""
from math import factorial

CROSS = "x"


def change(row: tuple[int, ...], notation: str) -> tuple[int, ...]:
    """Apply one place-notation change ('x' = swap every pair; '14' = bells in
    those places stay, remaining adjacent places swap)."""
    n = len(row)
    held = set() if notation == CROSS else {int(c) for c in notation}
    r = list(row)
    i = 1
    while i < n:
        if i in held or (i + 1) in held:
            i += 1
            continue
        r[i - 1], r[i] = r[i], r[i - 1]
        i += 2
    return tuple(r)


def ring(methods: list[str], start=(1, 2, 3, 4)) -> list[tuple[int, ...]]:
    rows = [start]
    for m in methods:
        rows.append(change(rows[-1], m))
    return rows


# Lead: x14x14x14x then the lead end "12" (plain). The plain course of Plain
# Bob Minimus is 3 leads of 8 changes and is already the full extent.
LEAD = ["x", "14", "x", "14", "x", "14", "x"]


def plain_bob_minimus() -> list[tuple[int, ...]]:
    return ring((LEAD + ["12"]) * 3)


if __name__ == "__main__":
    rows = plain_bob_minimus()
    for r in rows:
        print("".join(map(str, r)))
    body = rows[:-1]
    print("distinct:", len(set(body)), "of", factorial(4), "| ends in rounds:", rows[-1] == rows[0])
