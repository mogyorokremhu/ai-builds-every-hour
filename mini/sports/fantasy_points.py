"""Fantasy-football style points calculator with a configurable scoring table."""
SCORING = {"pass_yd": 0.04, "pass_td": 4, "int": -2, "rush_yd": 0.1, "rush_td": 6,
           "rec": 1, "rec_yd": 0.1, "rec_td": 6, "fumble": -2}


def points(stats: dict[str, float], table: dict[str, float] = SCORING) -> float:
    unknown = set(stats) - set(table)
    if unknown:
        raise KeyError(f"unknown stat(s): {sorted(unknown)}")
    return round(sum(table[k] * v for k, v in stats.items()), 2)


def main() -> None:
    players = {
        "QB": {"pass_yd": 312, "pass_td": 3, "int": 1, "rush_yd": 14},
        "RB": {"rush_yd": 118, "rush_td": 1, "rec": 4, "rec_yd": 31, "fumble": 1},
        "WR": {"rec": 9, "rec_yd": 131, "rec_td": 1},
    }
    for pos, s in sorted(players.items(), key=lambda kv: -points(kv[1])):
        print(f"{pos}: {points(s):6.2f}")
    half = dict(SCORING, rec=0.5)
    print("WR in half-PPR:", points(players["WR"], half))


if __name__ == "__main__":
    main()
