"""Stripe planner: yarn rows per colour for a striped piece with a repeating colour sequence."""
import sys


def plan(total_rows: int, colours: list[str], rows_each: int) -> dict[str, int]:
    """Rows knitted in each colour when cycling through ``colours``, ``rows_each`` rows at a time."""
    if not colours or rows_each < 1:
        raise ValueError("need colours and rows_each >= 1")
    counts = {c: 0 for c in colours}
    row = 0
    while row < total_rows:
        for c in colours:
            take = min(rows_each, total_rows - row)
            if take <= 0:
                break
            counts[c] += take
            row += take
    return counts


if __name__ == "__main__":
    for colour, n in plan(60, ["red", "cream", "navy"], 4).items():
        print(f"{colour:6} {n} rows")
