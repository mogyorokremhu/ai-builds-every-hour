"""Spot 'musical' rows (rounds, queens, tittums, rollups) in a list of rows."""
from plain_hunt import plain_hunt


def musical(row: tuple[int, ...]) -> str | None:
    n = len(row)
    if row == tuple(range(1, n + 1)):
        return "rounds"
    if row == tuple(range(n, 0, -1)):
        return "backrounds"
    odds = tuple(range(1, n + 1, 2))
    evens = tuple(range(2, n + 1, 2))
    if row == odds + evens:
        return "queens"
    if row == tuple(x for pair in zip(range(1, n // 2 + 1), range(n // 2 + 1, n + 1)) for x in pair):
        return "tittums"
    if row[-4:] == tuple(range(n - 3, n + 1)) and n >= 5:
        return "rollup"
    return None


if __name__ == "__main__":
    for r in plain_hunt(6):
        tag = musical(r)
        if tag:
            print("".join(map(str, r)), tag)
