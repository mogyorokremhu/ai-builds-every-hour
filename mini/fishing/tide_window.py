"""Pick the best fishing window around a tide: moving water 1-2 h either side of high/low slack."""
from datetime import datetime, timedelta

def windows(slack_times: list[datetime], before_h: float = 1.5, after_h: float = 0.5) -> list[tuple[datetime, datetime]]:
    """Return (start, end) windows around each slack-water time."""
    return [(t - timedelta(hours=before_h), t + timedelta(hours=after_h)) for t in slack_times]

if __name__ == "__main__":
    highs = [datetime(2026, 12, 22, 6, 40), datetime(2026, 12, 22, 19, 5)]
    for s, e in windows(highs):
        print(f"{s:%H:%M} - {e:%H:%M}")
