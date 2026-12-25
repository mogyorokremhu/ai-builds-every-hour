"""Check byes in a round-robin with an odd player count are spread evenly (circle method)."""


def circle_rounds(n: int) -> list[list[tuple[int, int]]]:
    players = list(range(n)) + ([None] if n % 2 else [])
    m = len(players)
    rounds = []
    for _ in range(m - 1):
        rounds.append([(players[i], players[m - 1 - i]) for i in range(m // 2)])
        players = [players[0], players[-1]] + players[1:-1]
    return rounds


def bye_counts(n: int) -> dict[int, int]:
    counts = {i: 0 for i in range(n)}
    for r in circle_rounds(n):
        for a, b in r:
            if a is None:
                counts[b] += 1
            elif b is None:
                counts[a] += 1
    return counts


if __name__ == "__main__":
    c = bye_counts(7)
    assert set(c.values()) == {1}
    assert all(v == 0 for v in bye_counts(8).values())
    print(c)
