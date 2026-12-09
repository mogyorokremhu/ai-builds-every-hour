"""Bit-count quiz: how many 1 bits does a number have? Usage: python bitcount_quiz.py [--auto] [--n 5] [--seed 1]"""
import argparse
import random


def make_question(rng: random.Random) -> tuple[str, str]:
    n = rng.randint(1, 255)
    return f"How many 1 bits in {n} ({n:08b})?", str(bin(n).count("1"))


def main() -> None:
    p = argparse.ArgumentParser()
    p.add_argument("--auto", action="store_true")
    p.add_argument("--n", type=int, default=5)
    p.add_argument("--seed", type=int, default=1)
    args = p.parse_args()
    rng = random.Random(args.seed)
    score = 0
    for _ in range(args.n):
        q, a = make_question(rng)
        ans = a if args.auto else input(q + " ").strip()
        if args.auto:
            print(q, ans)
        ok = ans == a
        score += ok
        print("correct" if ok else f"wrong, answer {a}")
    print(f"Score: {score}/{args.n}")


if __name__ == "__main__":
    main()
