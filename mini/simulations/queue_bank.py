"""Single-teller bank queue (M/M/1) simulation vs theory. Usage: python queue_bank.py [customers] [seed]"""
import random
import sys


def run(arrival: float, service: float, customers: int, seed: int = 1) -> float:
    rng = random.Random(seed)
    t = free_at = total_wait = 0.0
    for _ in range(customers):
        t += rng.expovariate(arrival)
        start = max(t, free_at)
        total_wait += start - t
        free_at = start + rng.expovariate(service)
    return total_wait / customers


if __name__ == "__main__":
    n = int(sys.argv[1]) if len(sys.argv) > 1 else 50000
    seed = int(sys.argv[2]) if len(sys.argv) > 2 else 1
    mu = 1.0
    print("load  simulated_wait  theory_wait")
    for rho in (0.3, 0.5, 0.7, 0.9):
        print(f"{rho:4.1f}  {run(rho, mu, n, seed):14.2f}  {rho / (mu * (1 - rho)):11.2f}")
