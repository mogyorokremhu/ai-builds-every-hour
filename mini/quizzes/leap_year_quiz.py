"""Leap year quiz: is this year a leap year? Usage: python leap_year_quiz.py [--auto] [--n 5] [--seed 1]"""
import argparse
import random


def is_leap(y: int) -> bool:
    return y % 4 == 0 and (y % 100 != 0 or y % 400 == 0)


def make_question(rng: random.Random) -> tuple[str, str]:
    y = rng.choice([1600, 1700, 1800, 1900, 2000, 2100]) if rng.random() < 0.3 else rng.randint(1900, 2100)
    return f"Is {y} a leap year? (y/n)", "y" if is_leap(y) else "n"


def main() -> None:
    p = argparse.ArgumentParser()
    p.add_argument("--auto", action="store_true")
    p.add_argument("--n", type=int, default=5)
    p.add_argument("--seed", type=int, default=1)
    args = p.parse_args()
    rng = random.Random(args.seed)
    score = 0
    for i in range(1, args.n + 1):
        q, ans = make_question(rng)
        if args.auto:
            given = ans if rng.random() < 0.8 else "?"
            print(f"Q{i}: {q} {given}")
        else:
            try:
                given = input(f"Q{i}: {q} ").strip().lower()
            except EOFError:
                break
        score += given == ans
    print(f"Score: {score}/{args.n}")


if __name__ == "__main__":
    main()
