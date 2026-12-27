"""Balking: customers refuse to join long lines; throughput stays below demand."""
import random


def simulate(balk_len: int, lam: float = 1.5, n: int = 100_000, seed: int = 8) -> tuple[float, float]:
    rng = random.Random(seed)
    t, joined = 0.0, 0
    done: list[float] = []
    wait_total = 0.0
    for _ in range(n):
        t += rng.expovariate(lam)
        done = [d for d in done if d > t]
        if len(done) >= balk_len:
            continue
        start = done[-1] if done else t
        wait_total += start - t
        done.append(start + rng.expovariate(1.0))
        joined += 1
    return joined / n, wait_total / max(joined, 1)


if __name__ == "__main__":
    prev_wait = -1.0
    for k in (2, 4, 8):
        frac, wait = simulate(k)
        print(f"balk at {k}: {frac:.1%} join, mean wait {wait:.2f}")
        assert wait > prev_wait
        prev_wait = wait
    print("ok: tolerating longer lines serves more people but waits grow")
