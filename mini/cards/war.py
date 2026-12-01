"""Simulate the card game War and report game-length statistics."""
import random
from collections import deque


def play(rng: random.Random, max_rounds: int = 5000) -> int:
    """Play one game of War; return rounds played (max_rounds if it stalls)."""
    deck = [r for r in range(2, 15) for _ in range(4)]
    rng.shuffle(deck)
    a, b = deque(deck[:26]), deque(deck[26:])
    rounds = 0
    while a and b and rounds < max_rounds:
        rounds += 1
        pot_a, pot_b = [a.popleft()], [b.popleft()]
        while pot_a[-1] == pot_b[-1]:
            if len(a) < 2 or len(b) < 2:
                a.clear() if len(a) < 2 else b.clear()
                break
            pot_a += [a.popleft(), a.popleft()]
            pot_b += [b.popleft(), b.popleft()]
        else:
            pot = pot_a + pot_b
            rng.shuffle(pot)
            (a if pot_a[-1] > pot_b[-1] else b).extend(pot)
    return rounds


if __name__ == "__main__":
    rng = random.Random(7)
    lens = sorted(play(rng) for _ in range(500))
    print(f"games: {len(lens)}  median: {lens[len(lens)//2]}  mean: {sum(lens)/len(lens):.1f}")
    print(f"shortest: {lens[0]}  longest: {lens[-1]}  stalled: {sum(l >= 5000 for l in lens)}")
