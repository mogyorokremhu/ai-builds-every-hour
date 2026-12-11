"""Mexican Train: greedily extend a train from the engine double, longest-chain search per hand."""
import random


def best_train(hand, engine):
    """Longest train starting at `engine` (a pip value) using tiles from `hand`; returns list of oriented tiles."""
    best = []

    def go(end, left, chain):
        nonlocal best
        if len(chain) > len(best):
            best = chain[:]
        for i, (a, b) in enumerate(left):
            for x, y in ((a, b), (b, a)):
                if x == end:
                    go(y, left[:i] + left[i + 1:], chain + [(x, y)])

    go(engine, list(hand), [])
    return best


if __name__ == "__main__":
    rng = random.Random(12)
    deck = [(a, b) for a in range(13) for b in range(a, 13)]
    rng.shuffle(deck)
    hand = deck[:12]
    train = best_train(hand, 12)
    print("hand :", hand)
    print("train:", train, f"({len(train)} tiles)")
    assert all(train[i][1] == train[i + 1][0] for i in range(len(train) - 1))
    assert not train or train[0][0] == 12
    assert best_train([(1, 2), (2, 3)], 1) == [(1, 2), (2, 3)]
    assert best_train([(5, 5)], 1) == []
    print("ok")
