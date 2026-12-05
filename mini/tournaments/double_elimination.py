"""Double elimination: a player is out after two losses; count games played."""
import random


def play(n: int, skill: list[float], seed: int = 0) -> tuple[int, int, int]:
    """Simulate; return (champion, games, grand_final_resets). Uses pooled-queue simplification."""
    rng = random.Random(seed)
    winners = list(range(n))
    losers: list[int] = []
    games = 0

    def match(a: int, b: int) -> tuple[int, int]:
        nonlocal games
        games += 1
        return (a, b) if rng.random() < skill[a] / (skill[a] + skill[b]) else (b, a)

    while len(winners) > 1:
        nxt, drop = [], []
        for i in range(0, len(winners) - 1, 2):
            w, l = match(winners[i], winners[i + 1])
            nxt.append(w)
            drop.append(l)
        if len(winners) % 2:
            nxt.append(winners[-1])
        winners = nxt
        losers += drop
        while len(losers) > 1 and len(losers) > len(winners):
            nl = []
            for i in range(0, len(losers) - 1, 2):
                w, _ = match(losers[i], losers[i + 1])
                nl.append(w)
            if len(losers) % 2:
                nl.append(losers[-1])
            losers = nl
    wc = winners[0]
    lc = losers[0] if losers else None
    resets = 0
    if lc is not None:
        w, l = match(wc, lc)
        if w == lc:
            resets = 1
            w, l = match(wc, lc)
        wc = w
    return wc, games, resets


if __name__ == "__main__":
    for n in (4, 8, 16):
        champ, games, resets = play(n, [1.0] * n, seed=n)
        assert 0 <= champ < n
        assert games <= 2 * n - 1 + 1 and games >= n - 1
        print(n, "players:", games, "games, champion", champ, "reset" if resets else "")
