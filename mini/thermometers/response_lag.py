"""First-order thermometer lag: reading after time t when dipped into a bath."""
import math


def reading(t0: float, bath: float, tau: float, t: float) -> float:
    return bath + (t0 - bath) * math.exp(-t / tau)


def time_to_within(t0: float, bath: float, tau: float, err: float) -> float:
    return tau * math.log(abs(t0 - bath) / err)


if __name__ == "__main__":
    for t in (0, 5, 10, 20, 40):
        print(f"t={t:3d}s  reads {reading(20, 100, 10, t):6.2f} C")
    s = time_to_within(20, 100, 10, 0.5)
    print(f"within 0.5 C after {s:.1f} s")
    assert abs(reading(20, 100, 10, 10) - (100 - 80 / math.e)) < 1e-9
