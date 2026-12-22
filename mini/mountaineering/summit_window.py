"""Plan an alpine start: work back from a turnaround time to a wake-up time.

Usage: python summit_window.py   (prints a demo plan)
"""
from __future__ import annotations

from datetime import datetime, timedelta


def plan(turnaround: str, ascent_h: float, summit_h: float = 0.25,
         breakfast_min: int = 40, approach_min: int = 30, margin_h: float = 1.0):
    """Return a dict of clock times for an HH:MM turnaround deadline.

    The deadline is when you must be back-ascending-complete (on the summit or turning).
    Start time = deadline - ascent time - margin.
    """
    deadline = datetime.strptime(turnaround, "%H:%M")
    start = deadline - timedelta(hours=ascent_h + margin_h)
    leave_hut = start - timedelta(minutes=approach_min)
    wake = leave_hut - timedelta(minutes=breakfast_min)
    return {
        "wake": wake.strftime("%H:%M"),
        "leave_hut": leave_hut.strftime("%H:%M"),
        "start_climb": start.strftime("%H:%M"),
        "summit_by": (start + timedelta(hours=ascent_h)).strftime("%H:%M"),
        "turnaround": turnaround,
        "summit_stay_min": int(summit_h * 60),
    }


if __name__ == "__main__":
    for k, v in plan("11:00", ascent_h=4.5).items():
        print(f"{k:>16}: {v}")
