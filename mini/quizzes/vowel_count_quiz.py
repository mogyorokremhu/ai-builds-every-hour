"""Vowel count quiz: how many vowels in a word? Usage: python vowel_count_quiz.py [--auto] [--n 5] [--seed 1]"""
import argparse
import random

WORDS = ["galaxy", "treasure", "quiz", "rhythm", "education", "banana", "sequoia", "strength", "aeroplane", "umbrella"]


def make_question(rng: random.Random) -> tuple[str, str]:
    w = rng.choice(WORDS)
    return f"Vowels (aeiou) in '{w}' =", str(sum(c in "aeiou" for c in w))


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
