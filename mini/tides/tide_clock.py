"""Tide clock: high tide is ~50.47 minutes later each day (lunar day 24h50m)."""
import sys

LUNAR_DELAY_MIN = 50.47


def next_high_times(first_high_hhmm: str, days: int = 7) -> list[str]:
    h, m = (int(x) for x in first_high_hhmm.split(":"))
    base = h * 60 + m
    out = []
    for d in range(days):
        t = (base + d * LUNAR_DELAY_MIN) % (24 * 60)
        out.append(f"{int(t // 60):02d}:{int(t % 60):02d}")
    return out


def main() -> None:
    start = sys.argv[1] if len(sys.argv) > 1 else "06:30"
    for i, t in enumerate(next_high_times(start), 1):
        print(f"day {i}: high water ~{t}")


if __name__ == "__main__":
    main()
