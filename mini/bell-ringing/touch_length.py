"""Touch length: how many rows a plain hunt on n bells takes to come round."""


def hunt_row(row: list[int], step: int) -> list[int]:
    """One plain-hunt change: swap all pairs, alternating pairing offset."""
    out = list(row)
    start = step % 2
    for i in range(start, len(out) - 1, 2):
        out[i], out[i + 1] = out[i + 1], out[i]
    return out


def lead_length(n: int) -> int:
    """Rows in a full plain-hunt course before rounds recur (2n for n bells, n >= 4)."""
    rounds = list(range(1, n + 1))
    row, count = rounds, 0
    while True:
        row = hunt_row(row, count)
        count += 1
        if row == rounds:
            return count


if __name__ == "__main__":
    for n in range(2, 9):
        print(n, "bells:", lead_length(n), "changes")
