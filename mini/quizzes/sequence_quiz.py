"""Sequence quiz: find the next number in an arithmetic, geometric or Fibonacci-like sequence.
Usage: python sequence_quiz.py [--auto] [--n 5] [--seed 1]"""
import argparse
import random


def make_question(rng: random.Random) -> tuple[str, str]:
    kind = rng.choice(["arith", "geom", "fib"])
    if kind == "arith":
        a, d = rng.randint(1, 20), rng.randint(2, 9)
        seq = [a + i * d for i in range(5)]
    elif kind == "geom":
        a, r = rng.randint(1, 5), rng.randint(2, 4)
        seq = [a * r**i for i in range(5)]
    else:
        seq = [rng.randint(1, 5), rng.randint(1, 5)]
        while len(seq) < 5:
            seq.append(seq[-1] + seq[-2])
    return "Next: " + ", ".join(map(str, seq[:4])) + ", ?", str(seq[4])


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
