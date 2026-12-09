"""Digit-sum quiz: sum the digits, or find the digital root. Usage: python digitsum_quiz.py [--auto] [--n 5] [--seed 1]"""
import argparse
import random


def digital_root(n: int) -> int:
    return 0 if n == 0 else 1 + (n - 1) % 9


def make_question(rng: random.Random) -> tuple[str, str]:
    n = rng.randint(100, 99999)
    if rng.random() < 0.5:
        return f"Sum of the digits of {n} =", str(sum(map(int, str(n))))
    return f"Digital root of {n} (repeat until one digit) =", str(digital_root(n))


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
