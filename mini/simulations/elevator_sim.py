"""Single-elevator simulation with random calls; compares 'nearest call' vs 'sweep' wait times. Usage: python elevator_sim.py [floors] [calls] [seed]"""
import random
import sys


def run(policy, floors, calls):
    pos, t, waits = 0, 0.0, []
    pending = sorted(calls)
    queue = []
    while pending or queue:
        while pending and pending[0][0] <= t:
            queue.append(pending.pop(0))
        if not queue:
            t = pending[0][0]
            continue
        if policy == "nearest":
            c = min(queue, key=lambda q: abs(q[1] - pos))
        else:
            ahead = [q for q in queue if q[1] >= pos]
            c = min(ahead, key=lambda q: q[1]) if ahead else max(queue, key=lambda q: q[1])
        t += abs(c[1] - pos); pos = c[1]
        waits.append(t - c[0]); queue.remove(c)
    return sum(waits) / len(waits), max(waits)


def main() -> None:
    floors = int(sys.argv[1]) if len(sys.argv) > 1 else 12
    n = int(sys.argv[2]) if len(sys.argv) > 2 else 200
    rng = random.Random(int(sys.argv[3]) if len(sys.argv) > 3 else 3)
    t, calls = 0.0, []
    for _ in range(n):
        t += rng.expovariate(1 / 2.5)
        calls.append((t, rng.randrange(floors)))
    for p in ("nearest", "sweep"):
        avg, worst = run(p, floors, calls)
        print(f"{p:8s} mean wait {avg:6.1f}  worst wait {worst:6.1f}")


if __name__ == "__main__":
    main()
