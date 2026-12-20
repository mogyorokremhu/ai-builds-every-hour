"""Pick a neck width for a target duration and list the classic hourglass sizes."""
from sand_flow import run_time_s

CLASSIC = {"egg timer": 3, "tea": 5, "tooth brushing": 2, "chess blitz": 10, "sermon": 30, "hour": 60}


def best_neck_mm(minutes: float, sand_g: float = 40.0) -> float:
    lo, hi = 0.5, 20.0
    for _ in range(50):
        mid = (lo + hi) / 2
        if run_time_s(sand_g, mid) / 60 > minutes:
            lo = mid
        else:
            hi = mid
    return round((lo + hi) / 2, 2)


if __name__ == "__main__":
    for name, mins in CLASSIC.items():
        print(f"{name:15s} {mins:3d} min -> neck {best_neck_mm(mins):.2f} mm (40 g sand)")
