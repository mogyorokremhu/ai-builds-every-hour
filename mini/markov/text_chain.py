"""Word-level Markov chain text generator with a deterministic seed."""
import random
from collections import defaultdict

CORPUS = ("the cat sat on the mat and the dog sat on the log "
          "the cat saw the dog and the dog saw the cat "
          "a bird sat on the log and the cat watched the bird")


def build(words: list[str], order: int = 1) -> dict[tuple, list[str]]:
    """Map each `order`-gram to the list of words that follow it."""
    table: dict[tuple, list[str]] = defaultdict(list)
    for i in range(len(words) - order):
        table[tuple(words[i:i + order])].append(words[i + order])
    return dict(table)


def generate(table: dict, length: int, seed: int = 1) -> str:
    rng = random.Random(seed)
    state = rng.choice(sorted(table))
    out = list(state)
    while len(out) < length:
        nxt = table.get(tuple(out[-len(state):]))
        if not nxt:
            state = rng.choice(sorted(table))
            nxt = [state[0]]
        out.append(rng.choice(nxt))
    return " ".join(out)


if __name__ == "__main__":
    words = CORPUS.split()
    t = build(words, 1)
    assert all(w in words for ws in t.values() for w in ws)
    assert generate(t, 12, 3) == generate(t, 12, 3)
    print(generate(t, 20, 7))
    print(generate(build(words, 2), 20, 7))
    print("ok")
