"""Damped pendulum: amplitude decay, quality factor and the number of swings to halve."""
import math

G = 9.81


def damped_omega(length: float, gamma: float) -> float:
    """Angular frequency of damped small oscillations (damping term gamma, in 1/s)."""
    w0 = math.sqrt(G / length)
    if gamma >= w0:
        raise ValueError("overdamped: no oscillation")
    return math.sqrt(w0 ** 2 - gamma ** 2)


def q_factor(length: float, gamma: float) -> float:
    return math.sqrt(G / length) / (2 * gamma)


def swings_to_half(length: float, gamma: float) -> float:
    """Number of full periods until the amplitude falls to one half."""
    period = 2 * math.pi / damped_omega(length, gamma)
    return math.log(2) / gamma / period


if __name__ == "__main__":
    for g in (0.01, 0.05, 0.2):
        print(f"gamma={g}: Q={q_factor(1, g):.1f}, halves after {swings_to_half(1, g):.1f} swings")
