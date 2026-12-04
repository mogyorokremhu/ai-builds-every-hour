"""Deal hands from a double-six set and score them (Draw-game style)."""
import random


def domino_set(n: int = 6) -> list[tuple[int, int]]:
    """All tiles (a, b) with 0 <= a <= b <= n."""
    return [(a, b) for a in range(n + 1) for b in range(a, n + 1)]


def deal(players: int = 4, size: int = 7, seed: int = 1) -> list[list[tuple[int, int]]]:
    tiles = domino_set(6)
    random.Random(seed).shuffle(tiles)
    return [tiles[i * size:(i + 1) * size] for i in range(players)]


def score(hand: list[tuple[int, int]]) -> int:
    return sum(a + b for a, b in hand)


def highest_double(hand: list[tuple[int, int]]) -> int:
    d = [a for a, b in hand if a == b]
    return max(d) if d else -1


if __name__ == "__main__":
    hands = deal()
    for i, h in enumerate(hands):
        print(f"P{i + 1}: {h} pips={score(h)} top double={highest_double(h)}")
    flat = [t for h in hands for t in h]
    assert len(set(flat)) == 28 and sum(map(score, hands)) == 168
    assert deal(seed=5) == deal(seed=5)
    print("ok")
