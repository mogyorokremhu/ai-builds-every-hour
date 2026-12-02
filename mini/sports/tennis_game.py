"""Tennis scoring: simulate games and sets from a per-point win probability."""
import random

CALLS = ["0", "15", "30", "40"]


def call(a: int, b: int) -> str:
    if a >= 3 and b >= 3:
        if a == b:
            return "deuce"
        return ("adv A" if a > b else "adv B")
    return f"{CALLS[min(a, 3)]}-{CALLS[min(b, 3)]}"


def play_game(p: float, rng: random.Random) -> int:
    """Return 0 if server wins the game, 1 otherwise."""
    a = b = 0
    while True:
        if rng.random() < p:
            a += 1
        else:
            b += 1
        if max(a, b) >= 4 and abs(a - b) >= 2:
            return 0 if a > b else 1


def main() -> None:
    rng = random.Random(7)
    for p in (0.5, 0.55, 0.6, 0.65):
        n = 20000
        wins = sum(play_game(p, rng) == 0 for _ in range(n))
        print(f"point win {p:.2f} -> game win {wins / n:.3f}")
    print(call(3, 3), call(4, 3), call(2, 1))


if __name__ == "__main__":
    main()
