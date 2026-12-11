"""Two-envelope paradox: always-switching gains nothing; a random threshold strategy does."""
import random


def play(strategy: str, trials: int = 50000, seed: int = 1) -> float:
    """Average payout. Envelopes hold X and 2X with X uniform in 1..100."""
    rng = random.Random(seed)
    total = 0
    for _ in range(trials):
        x = rng.randint(1, 100)
        env = [x, 2 * x]
        rng.shuffle(env)
        mine, other = env
        if strategy == "keep":
            total += mine
        elif strategy == "switch":
            total += other
        elif strategy == "threshold":  # switch when the seen amount is small
            total += other if mine < rng.uniform(1, 200) else mine
        else:
            raise ValueError(strategy)
    return total / trials


if __name__ == "__main__":
    k, s, t = (play(n) for n in ("keep", "switch", "threshold"))
    print(f"keep={k:.2f} switch={s:.2f} threshold={t:.2f}")
    assert abs(k - s) < 1.0
    assert t > k
    print("ok")
