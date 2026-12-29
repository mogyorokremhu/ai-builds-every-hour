"""Rubber band stiffness fatigue: each 100 shots loses a fixed fraction of k."""


def stiffness_after(k0: float, shots: int, loss_per_100: float = 0.04) -> float:
    return k0 * (1 - loss_per_100) ** (shots / 100)


def shots_until(k0: float, fraction: float, loss_per_100: float = 0.04) -> int:
    import math
    return int(100 * math.log(fraction) / math.log(1 - loss_per_100))


if __name__ == "__main__":
    for n in (0, 100, 500, 1000):
        print(n, round(stiffness_after(300, n), 1))
    print("replace at 70%:", shots_until(300, 0.7), "shots")
