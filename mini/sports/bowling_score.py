"""Ten-pin bowling scorer: give a roll sequence, get frame-by-frame totals."""


def score(rolls: list[int]) -> list[int]:
    """Return cumulative score after each of the 10 frames."""
    totals, total, i = [], 0, 0
    for frame in range(10):
        if rolls[i] == 10:
            total += 10 + rolls[i + 1] + rolls[i + 2]
            i += 1
        elif rolls[i] + rolls[i + 1] == 10:
            total += 10 + rolls[i + 2]
            i += 2
        else:
            total += rolls[i] + rolls[i + 1]
            i += 2
        totals.append(total)
    return totals


def main() -> None:
    games = {
        "perfect": [10] * 12,
        "gutter": [0] * 20,
        "all spares": [5] * 21,
        "mixed": [10, 7, 3, 9, 0, 10, 0, 8, 8, 2, 0, 6, 10, 10, 10, 8, 1],
    }
    for name, rolls in games.items():
        t = score(rolls)
        print(f"{name:<11} {t[-1]:>3}  frames: {t}")


if __name__ == "__main__":
    main()
