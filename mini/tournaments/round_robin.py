"""Round-robin schedule via the circle method, with a validity check."""
from itertools import combinations


def round_robin(teams: list[str]) -> list[list[tuple[str, str]]]:
    """Return rounds of pairings; every team meets every other exactly once."""
    ts = list(teams)
    if len(ts) % 2:
        ts.append("BYE")
    n = len(ts)
    rounds = []
    for _ in range(n - 1):
        rounds.append([(ts[i], ts[n - 1 - i]) for i in range(n // 2)
                       if "BYE" not in (ts[i], ts[n - 1 - i])])
        ts = [ts[0], ts[-1]] + ts[1:-1]
    return rounds


def check(teams: list[str], rounds) -> bool:
    seen = {frozenset(p) for r in rounds for p in r}
    return seen == {frozenset(p) for p in combinations(teams, 2)} and \
        sum(len(r) for r in rounds) == len(seen)


if __name__ == "__main__":
    teams = ["Ants", "Bees", "Cats", "Dogs", "Eels"]
    rs = round_robin(teams)
    for i, r in enumerate(rs, 1):
        print(f"Round {i}: " + ", ".join(f"{a}-{b}" for a, b in r))
    assert check(teams, rs)
    print("schedule valid")
