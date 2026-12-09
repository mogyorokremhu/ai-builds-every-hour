"""Leap count quiz: how many leap years between two years (inclusive)? Usage: python leap_count_quiz.py [--auto] [--n 5] [--seed 1]"""
import argparse
import random


def leaps_upto(y: int) -> int:
    return y // 4 - y // 100 + y // 400


def make_question(rng: random.Random) -> tuple[str, str]:
    a = rng.randint(1900, 2000)
    b = a + rng.randint(5, 60)
    return f"Leap years from {a} to {b} inclusive =", str(leaps_upto(b) - leaps_upto(a - 1))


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
                given = input(f"Q{i}: {q} ").strip()
            except EOFError:
                break
        score += given == ans
    print(f"Score: {score}/{args.n}")


if __name__ == "__main__":
    main()
