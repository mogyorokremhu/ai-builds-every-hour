"""Binary-coded-decimal clock rendered in the terminal."""
from datetime import datetime


def bcd_rows(t: datetime) -> list[str]:
    digits = f"{t:%H%M%S}"
    rows = []
    for bit in (3, 2, 1, 0):
        rows.append(" ".join("●" if int(d) >> bit & 1 else "○" for d in digits))
    return rows


if __name__ == "__main__":
    now = datetime.now()
    print(f"{now:%H:%M:%S}")
    print("\n".join(bcd_rows(now)))
