"""Score a touch by counting musical rows (rounds, queens, kings, tittums, rollups)."""


def music_score(rows: list[tuple[int, ...]]) -> dict[str, int]:
    """Count special rows in a list of rows on any even number of bells."""
    n = len(rows[0])
    half = n // 2
    rounds = tuple(range(1, n + 1))
    queens = tuple(list(range(1, n, 2)) + list(range(2, n + 1, 2)))
    kings = tuple(list(range(n - 1, 0, -2)) + list(range(n, 0, -2)))[::1]
    tittums = tuple(x for i in range(half) for x in (i + 1, half + i + 1))
    counts = {"rounds": 0, "queens": 0, "kings": 0, "tittums": 0, "rollups": 0}
    for r in rows:
        if r == rounds:
            counts["rounds"] += 1
        if r == queens:
            counts["queens"] += 1
        if r == kings:
            counts["kings"] += 1
        if r == tittums:
            counts["tittums"] += 1
        if r[-4:] == tuple(range(n - 3, n + 1)) or r[-4:] == tuple(range(n, n - 4, -1)):
            counts["rollups"] += 1
    return counts


if __name__ == "__main__":
    demo = [(1, 2, 3, 4, 5, 6), (1, 3, 5, 2, 4, 6), (2, 1, 4, 3, 6, 5), (1, 4, 2, 5, 3, 6), (2, 3, 1, 6, 5, 4)]
    print(music_score(demo))
