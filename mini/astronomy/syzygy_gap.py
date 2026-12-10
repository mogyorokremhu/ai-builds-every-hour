"""Days between successive new moons (synodic month) from a reference new moon."""
import math

SYNODIC = 29.530588853
REF_NEW_MOON_JD = 2451550.1  # 2000-01-06 18:14 UTC


def next_new_moon(jd: float) -> float:
    """Julian date of the first mean new moon after ``jd``."""
    k = math.floor((jd - REF_NEW_MOON_JD) / SYNODIC) + 1
    return REF_NEW_MOON_JD + k * SYNODIC


def upcoming(jd: float, n: int = 5) -> list[float]:
    first = next_new_moon(jd)
    return [first + i * SYNODIC for i in range(n)]


if __name__ == "__main__":
    jd_now = 2461385.5  # 2026-12-10 00:00 UTC
    for i, d in enumerate(upcoming(jd_now)):
        print(f"new moon #{i + 1}: JD {d:.2f} (+{d - jd_now:.1f} days)")
