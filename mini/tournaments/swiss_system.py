"""Swiss-system pairing: players with equal scores meet, no rematches."""
import random


def pair_round(scores: dict[str, float], played: set[frozenset]) -> list[tuple[str, str]]:
    """Greedy pairing by score, avoiding rematches; odd player out gets a bye (None)."""
    order = sorted(scores, key=lambda p: (-scores[p], p))
    pairs, used = [], set()
    for p in order:
        if p in used:
            continue
        used.add(p)
        for q in order:
            if q not in used and frozenset((p, q)) not in played:
                used.add(q)
                pairs.append((p, q))
                break
        else:
            pairs.append((p, None))
    return pairs


def run(skill: dict[str, float], rounds: int, seed: int = 1) -> dict[str, float]:
    rng = random.Random(seed)
    scores = {p: 0.0 for p in skill}
    played: set[frozenset] = set()
    for _ in range(rounds):
        for a, b in pair_round(scores, played):
            if b is None:
                scores[a] += 1
                continue
            played.add(frozenset((a, b)))
            p = skill[a] / (skill[a] + skill[b])
            scores[a if rng.random() < p else b] += 1
    return scores


if __name__ == "__main__":
    skill = {f"P{i}": 10 - i for i in range(8)}
    scores = run(skill, 4)
    assert len(scores) == 8
    pairs = pair_round({p: 0.0 for p in skill}, set())
    assert len(pairs) == 4 and all(b for _, b in pairs)
    for p, s in sorted(scores.items(), key=lambda x: -x[1]):
        print(p, s)
