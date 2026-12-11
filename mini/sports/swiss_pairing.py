"""Swiss-system tournament pairing: group by score, pair top half vs bottom half, avoid rematches."""
import random


def pair_round(scores: dict[str, float], played: set[frozenset]) -> list[tuple[str, str]]:
    pool = sorted(scores, key=lambda p: (-scores[p], p))
    pairs: list[tuple[str, str]] = []

    def solve(rest: list[str]) -> bool:
        if not rest:
            return True
        first = rest[0]
        for other in rest[1:]:
            if frozenset((first, other)) in played:
                continue
            pairs.append((first, other))
            if solve([p for p in rest[1:] if p != other]):
                return True
            pairs.pop()
        return False

    if not solve(pool):
        raise ValueError("no rematch-free pairing exists")
    return pairs


def main() -> None:
    rng = random.Random(7)
    scores = {p: 0.0 for p in "ABCDEFGH"}
    played: set[frozenset] = set()
    for rnd in range(1, 4):
        pairs = pair_round(scores, played)
        for a, b in pairs:
            played.add(frozenset((a, b)))
            scores[rng.choice((a, b))] += 1
        print(f"round {rnd}:", ", ".join(f"{a}-{b}" for a, b in pairs))
    print("standings:", sorted(scores.items(), key=lambda kv: (-kv[1], kv[0])))


if __name__ == "__main__":
    main()
