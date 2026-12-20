"""Estimate a stamp's catalogue value from condition grade, centering and cancellation."""
from __future__ import annotations

GRADE = {"poor": 0.25, "fair": 0.5, "good": 0.75, "fine": 1.0, "very fine": 1.5, "extremely fine": 2.2, "superb": 3.5}
STATE = {"mint never hinged": 1.0, "mint hinged": 0.6, "unused no gum": 0.35, "used": 0.3, "cancelled to order": 0.15}


def estimate(base_value: float, grade: str, state: str, heavy_cancel: bool = False) -> float:
    """Value = base * grade factor * state factor, halved for a heavy cancel on used stamps."""
    value = base_value * GRADE[grade] * STATE[state]
    if heavy_cancel and state == "used":
        value *= 0.5
    return round(value, 2)


if __name__ == "__main__":
    for g in GRADE:
        print(f"{g:15} mint NH {estimate(40, g, 'mint never hinged'):8.2f}  used {estimate(40, g, 'used'):7.2f}")
    print("heavy cancel, fine used:", estimate(40, "fine", "used", heavy_cancel=True))
