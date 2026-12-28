"""Emergence dates for queen, worker and drone brood from the day the egg is laid."""
import sys
from datetime import date, timedelta

CYCLE = {"queen": (3, 8, 16), "worker": (3, 6, 21), "drone": (3, 7, 24)}  # egg, larva-open, total days


def schedule(kind: str, laid: date) -> dict[str, date]:
    egg, larva, total = CYCLE[kind]
    return {"hatch": laid + timedelta(days=egg), "capped": laid + timedelta(days=egg + larva),
            "emerges": laid + timedelta(days=total)}


if __name__ == "__main__":
    d = date.fromisoformat(sys.argv[1]) if len(sys.argv) > 1 else date(2026, 5, 1)
    for k in CYCLE:
        s = schedule(k, d)
        print(f"{k:6} hatch {s['hatch']} capped {s['capped']} emerges {s['emerges']}")
