"""Curling end scoring: only one team scores, one point per stone closer than the rival's best."""


def score_end(red: list[float], yellow: list[float]) -> tuple[str, int]:
    """Distances (cm) from the button of each team's stones in the house."""
    if not red and not yellow:
        return ("blank", 0)
    r = min(red, default=float("inf"))
    y = min(yellow, default=float("inf"))
    if r == y:
        return ("blank", 0)
    team, mine, other = ("red", red, y) if r < y else ("yellow", yellow, r)
    return (team, sum(1 for d in mine if d < other))


if __name__ == "__main__":
    print(score_end([10, 30, 80], [50, 90]))
    print(score_end([20], [20]))
