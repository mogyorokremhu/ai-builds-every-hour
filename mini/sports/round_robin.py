"""Round-robin schedule generator using the circle method."""


def schedule(teams: list[str]) -> list[list[tuple[str, str]]]:
    """Return rounds of pairings; a None bye is dropped."""
    ts = list(teams)
    if len(ts) % 2:
        ts.append(None)
    n = len(ts)
    rounds = []
    for _ in range(n - 1):
        rounds.append([(ts[i], ts[n - 1 - i]) for i in range(n // 2)
                       if ts[i] is not None and ts[n - 1 - i] is not None])
        ts = [ts[0], ts[-1]] + ts[1:-1]
    return rounds


def main() -> None:
    teams = ["A", "B", "C", "D", "E"]
    rounds = schedule(teams)
    for i, r in enumerate(rounds, 1):
        print(f"Round {i}: " + ", ".join(f"{a}-{b}" for a, b in r))
    pairs = {frozenset(p) for r in rounds for p in r}
    assert len(pairs) == 10


if __name__ == "__main__":
    main()
