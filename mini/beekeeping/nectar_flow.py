"""Hive scale-weight trace: classify days as nectar flow, dearth or neutral from daily weight change."""
import random


def simulate(days: int = 30, seed: int = 3):
    rng = random.Random(seed)
    w, out = 40.0, []
    for d in range(days):
        flow = 1.2 if 8 <= d <= 20 else -0.2
        w += flow + rng.uniform(-0.3, 0.3)
        out.append(round(w, 2))
    return out


def classify(weights):
    labels = []
    for a, b in zip(weights, weights[1:]):
        delta = b - a
        labels.append("flow" if delta > 0.5 else "dearth" if delta < -0.1 else "neutral")
    return labels


def main() -> None:
    w = simulate()
    for i, (lab, x) in enumerate(zip(classify(w), w[1:]), 1):
        print(f"day {i:2d} {x:6.2f} kg {lab}")
    print("flow days:", classify(w).count("flow"))


if __name__ == "__main__":
    main()
