"""Print a whole year as a 3-column grid of month calendars, Monday-first, with the marked day shown as **."""
import calendar
import sys
from datetime import date


def month_lines(year: int, month: int, mark: date | None = None) -> list[str]:
    cal = calendar.Calendar(firstweekday=0)
    lines = [calendar.month_name[month].center(20), "Mo Tu We Th Fr Sa Su"]
    for week in cal.monthdayscalendar(year, month):
        cells = []
        for d in week:
            s = f"{d:2d}" if d else "  "
            if mark and d and mark == date(year, month, d):
                s = "**"  # keeps the 2-character column width
            cells.append(s)
        lines.append(" ".join(cells))
    return lines


def year_grid(year: int, mark: date | None = None) -> str:
    out = [str(year).center(66)]
    for row in range(4):
        blocks = [month_lines(year, row * 3 + c + 1, mark) for c in range(3)]
        height = max(len(b) for b in blocks)
        for i in range(height):
            out.append("   ".join((b[i] if i < len(b) else "").ljust(20) for b in blocks).rstrip())
        out.append("")
    return "\n".join(out)


if __name__ == "__main__":
    y = int(sys.argv[1]) if len(sys.argv) > 1 else 2026
    print(year_grid(y, date(2026, 12, 21) if y == 2026 else None))
