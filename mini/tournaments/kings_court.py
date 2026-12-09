"""King of the court: winner stays on, challenger queue rotates. Who wins most games?"""
import random
from collections import deque


def win_share(skills: list[float], games: int = 20000, seed: int = 2) -> list[float]:
    """Fraction of games each player plays as the king's winner."""
    rng = random.Random(seed)
    queue = deque(range(len(skills)))
    king = queue.popleft()
    won = [0] * len(skills)
    for _ in range(games):
        c = queue.popleft()
        if rng.random() < skills[king] / (skills[king] + skills[c]):
            won[king] += 1
            queue.append(c)
        else:
            won[c] += 1
            queue.append(king)
            king = c
    return [w / games for w in won]


if __name__ == "__main__":
    skills = [1, 1, 1, 2, 4]
    shares = win_share(skills)
    for s, sh in zip(skills, shares):
        print(f"skill {s}: wins {sh:.1%} of games")
    assert abs(sum(shares) - 1) < 1e-9
    assert shares[4] == max(shares)
