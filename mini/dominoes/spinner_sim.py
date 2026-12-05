"""Seeded block-game simulation: two players play until someone is out or blocked."""
import random


def play(seed: int = 3) -> tuple[str, int, int]:
    rng = random.Random(seed)
    t = [(a, b) for a in range(7) for b in range(a, 7)]
    rng.shuffle(t)
    hands = [t[:7], t[7:14]]
    line: list[tuple[int, int]] = []
    ends: list[int] = []
    turn, passes = 0, 0
    while True:
        h = hands[turn]
        move = next((x for x in h if not ends or ends[0] in x or ends[1] in x), None)
        if move is None:
            passes += 1
            if passes == 2:
                return "blocked", sum(a + b for a, b in hands[0]), sum(a + b for a, b in hands[1])
        else:
            passes = 0
            h.remove(move)
            if not ends:
                ends = [move[0], move[1]]
            elif ends[0] in move:
                ends[0] = move[1] if move[0] == ends[0] else move[0]
            else:
                ends[1] = move[1] if move[0] == ends[1] else move[0]
            line.append(move)
            if not h:
                return f"player {turn + 1} out", sum(a + b for a, b in hands[0]), sum(a + b for a, b in hands[1])
        turn ^= 1


if __name__ == "__main__":
    for s in range(1, 4):
        print(s, play(s))
    assert play(3) == play(3)
