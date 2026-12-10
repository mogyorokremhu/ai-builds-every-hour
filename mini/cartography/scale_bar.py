"""Convert a map representative fraction (1:N) to ground distance per map cm and a scale bar."""
import sys

def ground_km_per_cm(n: int) -> float:
    return n / 100_000

def scale_bar(n: int, km_len: float, width: int = 40, max_km: float | None = None) -> str:
    cm = km_len / ground_km_per_cm(n)
    return f"|{'=' * max(1, round(cm * 2))}| {km_len:g} km ({cm:.2f} cm on paper)"

if __name__ == "__main__":
    n = int(sys.argv[1]) if len(sys.argv) > 1 else 250_000
    print(f"1:{n:,} -> 1 cm = {ground_km_per_cm(n):g} km")
    for km in (1, 5, 10):
        print(scale_bar(n, km))
