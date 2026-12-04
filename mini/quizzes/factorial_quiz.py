"""Factorial quiz: n! for small n, or which n gives a factorial. Usage: python factorial_quiz.py [--auto] [--n 5] [--seed 1]"""
import argparse
import random

import math


def make_question(rng: random.Random) -> tuple[str, str]:
    n = rng.randint(2, 8)
    if rng.random() < 0.5:
        return f"{n}! =", str(math.factorial(n))
    return f"Which n has n! = {math.factorial(n)}? n =", str(n)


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
                given = ""
        if given.lower() == ans.lower():
            score += 1
        else:
            print(f"  wrong, answer: {ans}")
    print(f"Score: {score}/{args.n}")


if __name__ == "__main__":
    main()
