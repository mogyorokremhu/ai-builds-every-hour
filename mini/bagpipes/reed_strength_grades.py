"""Map reed strength grades (soft..hard) to cutoff pressure and expected pitch sharpness."""
import math

GRADES = {"soft": 1.0, "medium-soft": 1.5, "medium": 2.0, "medium-hard": 2.5, "hard": 3.0}


def cutoff_pressure(grade: str, base_inwc: float = 20.0) -> float:
    """Approximate bag pressure (inches water column) at which the reed begins to sound."""
    return base_inwc + 4.0 * GRADES[grade]


def sharpness_cents(grade: str, bag_inwc: float = 30.0) -> float:
    """Pitch rise in cents when the bag pressure exceeds the cutoff (harder reeds rise less)."""
    over = max(0.0, bag_inwc - cutoff_pressure(grade))
    return 6.0 * over / GRADES[grade] ** 0.5


if __name__ == "__main__":
    for g in GRADES:
        print(f"{g:12s} cutoff {cutoff_pressure(g):5.1f} inWC  sharp {sharpness_cents(g):5.2f} c")
    assert cutoff_pressure("hard") > cutoff_pressure("soft")
    assert sharpness_cents("hard", 20) == 0
